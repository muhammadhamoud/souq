#!/usr/bin/env python3
"""
Extract Facebook scraped posts → structured Excel seed file.

Run from ANY directory:
    python facebook/extract_to_excel.py

Output: facebook/seed_data.xlsx
"""

import json
import re
import sys
from pathlib import Path

# ── Arabic-Indic / Persian → Western digit normalisation ──────────────────────
_DIGIT_TABLE = str.maketrans(
    "٠١٢٣٤٥٦٧٨٩"    # Arabic-Indic
    "۰۱۲۳۴۵۶۷۸۹",   # Persian
    "0123456789"
    "0123456789",
)

def normalize_digits(text: str) -> str:
    """Replace Arabic-Indic and Persian digits with Western digits (0-9)."""
    return text.translate(_DIGIT_TABLE) if text else text

try:
    import openpyxl
    from openpyxl.styles import Font, PatternFill, Alignment
    from openpyxl.utils import get_column_letter
except ImportError:
    sys.exit("Install openpyxl first:  pip install openpyxl")

# ── Paths ──────────────────────────────────────────────────────────────────────
BASE_DIR   = Path(__file__).parent
OUTPUT_DIR = BASE_DIR / "output"
EXCEL_OUT  = BASE_DIR / "seed_data.xlsx"

# ── Governorate keyword map ────────────────────────────────────────────────────
GOVERNORATE_KEYWORDS: dict[str, list[str]] = {
    "damascus":    ["دمشق", "الشام"],
    "rif_dimashq": ["ريف دمشق", "الريف الدمشقي", "بلودان", "زبداني", "قطنا", "جرمانا",
                    "دوما", "حرستا", "سقبا", "عربين", "مضايا", "بقين", "عين ترما"],
    "aleppo":      ["حلب", "الشهباء"],
    "homs":        ["حمص"],
    "hama":        ["حماة", "حماه"],
    "latakia":     ["اللاذقية", "اللاذقيه", "لاذقية", "لاذقيه"],
    "tartus":      ["طرطوس"],
    "idlib":       ["إدلب", "ادلب", "إدلب"],
    "daraa":       ["درعا"],
    "suwayda":     ["السويداء", "السويدا"],
    "hasakah":     ["الحسكة", "حسكة"],
    "deir_ezzor":  ["دير الزور", "ديرالزور"],
    "raqqa":       ["الرقة"],
    "quneitra":    ["القنيطرة"],
}


def detect_governorate(text: str) -> str:
    for slug, keywords in GOVERNORATE_KEYWORDS.items():
        for kw in keywords:
            if kw in text:
                return slug
    return ""


# ── Phone normalisation ────────────────────────────────────────────────────────
def extract_phones(text: str) -> list[str]:
    """Extract and return list of normalised Syrian phone numbers (963XXXXXXXXX)."""
    raw = re.findall(r'(?:\+?963|00963|0)?9\d[\d\s\-]{6,10}', text)
    seen: list[str] = []
    for r in raw:
        digits = re.sub(r'\D', '', r)
        if digits.startswith('963') and len(digits) >= 12:
            norm = digits[:12]
        elif digits.startswith('0') and len(digits) == 10:
            norm = '963' + digits[1:]
        elif len(digits) == 9 and digits.startswith('9'):
            norm = '963' + digits
        elif len(digits) == 10 and not digits.startswith('0') and not digits.startswith('963'):
            norm = '963' + digits
        else:
            continue
        if norm not in seen:
            seen.append(norm)
    return seen


# ── Post classification ────────────────────────────────────────────────────────
_PROPERTY_KW  = ['شقة','شقه','شقق','فيلا','فيلل','بيت','بيوت','أرض','ارض','مزرعة','مزرعه',
                 'طابق','عقار','عقارات','للبيع','للايجار','للإيجار','استديو','دور','منزل',
                 'بناء','محل','مستودع','مكتب','عيادة','مزاد','اكساء','كسوة']
_VEHICLE_KW   = ['سيارة','سيارات','مركبة','كيلومتر','كم مشي','محرك','موديل','بنزين','ديزل',
                 'ناقل حركة','4x4','SUV','بيك اب','شاحنة','دراجة','دفع رباعي']
_JOB_KW       = ['وظيفة','وظائف','مطلوب موظف','نبحث عن','للتوظيف','راتب','دوام كامل',
                 'وظيفة شاغرة','توظيف','دوام']
_CLASSIFIED_KW= ['أجهزة','موبايل','جوال','لابتوب','أثاث','أسرة','خزانة','تلفزيون',
                 'ثلاجة','غسالة','مكيف','كنبة','ملابس']


def classify_post(post: dict) -> str:
    group   = post.get('group_name', '')
    content = post.get('content', '')
    if any(k in group for k in ['عقار', 'سكن', 'شقق', 'بيوت', 'فيلا', 'أراضي', 'اراضي', 'Real Estate', 'عقارات']):
        return 'property'
    if any(k in group for k in ['سيارات', 'سيارة', 'مركبات', 'شاحنات']):
        return 'vehicle'
    if any(k in group for k in ['وظائف', 'توظيف', 'وظيفة']):
        return 'job'
    if any(k in group for k in ['بيع وشراء', 'سوق', 'منتجات', 'بضائع']):
        return 'classified'
    scores = {
        'property':   sum(1 for k in _PROPERTY_KW  if k in content),
        'vehicle':    sum(1 for k in _VEHICLE_KW   if k in content),
        'job':        sum(1 for k in _JOB_KW       if k in content),
        'classified': sum(1 for k in _CLASSIFIED_KW if k in content),
    }
    return max(scores, key=scores.get) if max(scores.values()) > 0 else 'property'


# ── Field extractors ───────────────────────────────────────────────────────────
def generate_title(content: str, post: dict | None = None) -> str:
    """
    Build a short, structured title from extracted fields.
    Falls back to the first meaningful line if nothing useful is found.
    """
    ptype = classify_post(post) if post else 'property'
    parts: list[str] = []

    if ptype == 'property':
        prop_type = detect_property_type(content)
        purpose   = detect_purpose(content)
        bedrooms  = extract_bedrooms(content)
        area      = extract_area(content)

        _PROP_LABELS = {
            'apartment': 'شقة', 'villa': 'فيلا', 'land': 'أرض',
            'farm': 'مزرعة', 'building': 'بناية', 'shop': 'محل',
            'warehouse': 'مستودع', 'office': 'مكتب', 'house': 'بيت',
            'chalet': 'شاليه',
        }
        label = _PROP_LABELS.get(prop_type, 'عقار')
        purpose_label = 'للإيجار' if purpose == 'for_rent' else 'للبيع'
        parts.append(f"{label} {purpose_label}")
        if bedrooms:
            parts.append(f"{bedrooms} غرف")
        if area:
            parts.append(f"{area}م")

    elif ptype == 'vehicle':
        make    = extract_vehicle_make(content)
        year    = extract_year(content)
        purpose = detect_purpose(content)

        purpose_label = 'للإيجار' if purpose == 'for_rent' else 'للبيع'
        base = ' '.join(filter(None, [make, year])) or 'سيارة'
        parts.append(f"{base} {purpose_label}")

    elif ptype == 'job':
        lines = [l.strip() for l in content.split('\n') if l.strip()]
        for line in lines[:6]:
            if not line.startswith('http') and len(line) > 4:
                parts.append(re.sub(r'See less$', '', line).strip()[:80])
                break

    else:  # classified
        lines = [l.strip() for l in content.split('\n') if l.strip()]
        for line in lines[:6]:
            if not line.startswith('http') and len(line) > 4:
                parts.append(re.sub(r'See less$', '', line).strip()[:80])
                break

    if parts:
        return ' '.join(parts)

    # fallback: first meaningful line
    lines = [l.strip() for l in content.split('\n') if l.strip()]
    for line in lines[:8]:
        if line.startswith('http') or re.match(r'^#+', line):
            continue
        clean = re.sub(r'See less$', '', line).strip()
        if clean and len(clean) > 4:
            return clean[:280]
    return lines[0][:280] if lines else 'إعلان'


def extract_price(text: str) -> tuple[int | float | None, str]:
    """
    Return (numeric_price, currency).
    Arabic-Indic / Persian digits are normalised to Western digits before parsing.
    Multipliers applied:  الف / ألف → ×1,000   مليون → ×1,000,000
    Purely numeric result stored as int or float; None when not found.
    """
    text = normalize_digits(text or "")

    def _num(raw: str) -> int | float:
        v = float(raw.replace("،", "").replace(",", ""))
        return int(v) if v.is_integer() else v

    N = r'\d[\d,،\.]*'   # must START with a digit

    # USD / دولار  (checked first — most specific)
    usd = re.search(rf'({N})\s*(?:دولار|\$|USD)', text)
    if usd:
        return _num(usd.group(1)), 'USD'

    # مليون  (millions)
    mil = re.search(rf'({N})\s*مليون', text)
    if mil:
        return int(_num(mil.group(1)) * 1_000_000), 'SYP'

    # الف / ألف / k  (thousands)
    alf = re.search(rf'({N})\s*(?:الف|ألف|k)\b', text, re.I)
    if alf:
        return int(_num(alf.group(1)) * 1_000), 'SYP'

    # explicit SYP marker (need ≥4 digits to avoid matching phone sub-parts)
    syp = re.search(r'(\d{4,}[\d,،\.]*)\s*(?:ليرة|ل\.س)', text)
    if syp:
        return _num(syp.group(1)), 'SYP'

    # price-keyword prefix: السعر / بسعر / etc. followed by a number
    kw = re.search(rf'(?:السعر|مطلوب|بسعر|ثمنه|بـ)\s*:?\s*({N})', text)
    if kw:
        return _num(kw.group(1)), 'SYP'

    return None, 'SYP'


def extract_area(text: str) -> int | float | str:
    """
    Return area as a number when the match is purely numeric, otherwise as text.
    Arabic-Indic / Persian digits are normalised first.
    """
    text = normalize_digits(text or "")

    def _num(raw: str) -> int | float:
        v = float(raw.replace("،", "").replace(",", ""))
        return int(v) if v.is_integer() else v

    patterns = [
        # "مساحة 230 م" / "مساحه 60متر" / "المساحة الكلية: 500 م مربع"
        re.compile(r'مساح[ةه]\s*(?:الكلية|الإجمالية|الاجمالية|الأرض)?\s*[:\s]\s*([\d,،\.]+)\s*(?:م\b|متر\b|م مربع|m\b)', re.U | re.I),
        # ".400 متر"  (Arabic punctuation before number)
        re.compile(r'[.،]\s*([\d,،\.]+)\s*(?:م\b|متر\b|م مربع)', re.U | re.I),
        # standalone "500 متر" / "500م" / "م²"
        re.compile(r'([\d,،\.]+)\s*(?:م2|م²|متر مربع|م\b(?!\s*\d))', re.U),
        # dunums
        re.compile(r'([\d,،\.]+)\s*(?:دنم\b|دونم\b)', re.U),
    ]
    for pat in patterns:
        m = pat.search(text)
        if m:
            raw = m.group(1)
            try:
                val = _num(raw)
                if 1 <= val <= 100_000:
                    return val
            except ValueError:
                pass
    return ''


def extract_bedrooms(text: str) -> str:
    text = normalize_digits(text or "")
    m = re.search(r'(\d+)\s*(?:غرف نوم|غرفة نوم|غرف|غرفة|أوضة|اوضة|اوضه)', text)
    return m.group(1) if m else ''


def extract_bathrooms(text: str) -> str:
    text = normalize_digits(text or "")
    m = re.search(r'(\d+)\s*(?:حمامات|حمام)', text)
    return m.group(1) if m else ''


def extract_floor(text: str) -> str:
    text = normalize_digits(text or "")
    m = re.search(r'(?:طابق|الطابق)\s*(?:ال)?(\d+|أول|ثاني|ثالث|رابع|خامس|سادس|سابع|أرضي)', text)
    if not m:
        return ''
    val = m.group(1)
    mapping = {'أول': '1', 'ثاني': '2', 'ثالث': '3', 'رابع': '4',
               'خامس': '5', 'سادس': '6', 'سابع': '7', 'أرضي': '0'}
    return mapping.get(val, val)


def detect_purpose(text: str) -> str:
    if any(k in text for k in ['للإيجار', 'للايجار', 'للاجار', 'ايجار', 'إيجار', 'اجار']):
        return 'for_rent'
    return 'for_sale'


def detect_property_type(text: str) -> str:
    checks = [
        ('apartment', ['شقة', 'شقه', 'شقق', 'استديو']),
        ('villa',     ['فيلا', 'فيلل']),
        ('land',      ['أرض', 'ارض', 'قطعة أرض', 'أراضي', 'اراضي']),
        ('farm',      ['مزرعة', 'مزرعه', 'مزارع']),
        ('building',  ['بناء', 'بناية', 'عمارة']),
        ('shop',      ['محل', 'دكان']),
        ('warehouse', ['مستودع', 'مخزن']),
        ('office',    ['مكتب']),
        ('house',     ['بيت', 'منزل', 'دار', 'دور']),
        ('chalet',    ['شاليه', 'شليه']),
    ]
    for ptype, keywords in checks:
        if any(k in text for k in keywords):
            return ptype
    return 'apartment'


def detect_vehicle_category(text: str) -> str:
    if any(k in text for k in ['دراجة', 'موتو', 'دراجات']):
        return 'motorbike'
    if any(k in text for k in ['شاحنة', 'قلاب', 'تريلة', 'باص', 'حافلة']):
        return 'commercial'
    if any(k in text for k in ['قارب', 'زورق']):
        return 'boat'
    return 'car'


def extract_year(text: str) -> str:
    m = re.search(r'\b(19[5-9]\d|20[0-3]\d)\b', text)
    return m.group(1) if m else ''


def extract_vehicle_make(text: str) -> str:
    makes = ['تويوتا', 'كيا', 'هيونداي', 'نيسان', 'هوندا', 'مرسيدس',
             'فولكسفاغن', 'شيفروليه', 'فورد', 'ميتسوبيشي', 'سوزوكي',
             'مازدا', 'بيجو', 'رينو', 'فيات', 'سكودا', 'لادا',
             'تشيري', 'جيلي', 'BMW', 'أودي', 'بي ام',
             'toyota', 'kia', 'hyundai', 'nissan', 'honda',
             'mercedes', 'bmw', 'audi', 'volkswagen', 'chevrolet',
             'ford', 'mitsubishi', 'suzuki', 'mazda', 'peugeot',
             'renault', 'fiat', 'skoda', 'lada', 'chery', 'geely']
    text_lower = text.lower()
    for make in makes:
        if make.lower() in text_lower:
            return make
    return ''


def extract_amenities(text: str) -> str:
    mapping = {
        'مسبح': 'pool', 'حديقة': 'garden', 'موقف': 'parking',
        'مصعد': 'elevator', 'طاقة شمسية': 'solar', 'مولدة': 'generator',
        'تحلية': 'water_purification', 'باربكيو': 'bbq',
        'تكييف': 'ac', 'تدفئة': 'heating', 'أمن': 'security',
        'حراسة': 'security', 'مجنزر': 'generator',
    }
    found = [en for ar, en in mapping.items() if ar in text]
    return json.dumps(list(dict.fromkeys(found)), ensure_ascii=False)


def detect_negotiable(text: str) -> bool:
    return any(k in text for k in ['قابل للتفاوض', 'التفاوض', 'البازار', 'مع المالك'])


# ── Excel helpers ──────────────────────────────────────────────────────────────
HEADER_FILL = PatternFill('solid', fgColor='1F497D')
HEADER_FONT = Font(color='FFFFFF', bold=True)


def make_sheet(wb: openpyxl.Workbook, name: str, columns: list[str]) -> openpyxl.worksheet.worksheet.Worksheet:
    ws = wb.create_sheet(name)
    for col_idx, col_name in enumerate(columns, 1):
        cell = ws.cell(row=1, column=col_idx, value=col_name)
        cell.font  = HEADER_FONT
        cell.fill  = HEADER_FILL
        cell.alignment = Alignment(horizontal='center')
        ws.column_dimensions[get_column_letter(col_idx)].width = max(18, len(col_name) + 4)
    return ws


# ── Column definitions (match DB field names) ──────────────────────────────────
USER_COLS = [
    'phone', 'email', 'first_name', 'last_name', 'full_name',
    'governorate_slug', 'source_post_id',
]

PROPERTY_COLS = [
    'source_post_id', 'phone',
    'listing_intent', 'title', 'description', 'purpose', 'category',
    'property_type', 'address_detail', 'governorate_slug',
    'price', 'currency', 'negotiable', 'hide_price',
    'bedrooms', 'bathrooms', 'area_sqm', 'floor_number',
    'furnishing', 'amenities', 'views_count', 'images',
]

VEHICLE_COLS = [
    'source_post_id', 'phone',
    'listing_intent', 'listing_type', 'category', 'title', 'description',
    'make', 'year', 'condition',
    'price', 'currency', 'negotiable',
    'governorate_slug', 'views_count', 'images',
]

CLASSIFIED_COLS = [
    'source_post_id', 'phone',
    'listing_type', 'title', 'description', 'condition',
    'price', 'currency', 'negotiable',
    'governorate_slug', 'views_count', 'images',
]

JOB_COLS = [
    'source_post_id', 'phone',
    'title', 'description', 'job_type', 'experience',
    'min_salary', 'max_salary', 'currency',
    'governorate_slug', 'views_count',
]


# ── Main ───────────────────────────────────────────────────────────────────────
def main() -> None:
    post_dirs = sorted(OUTPUT_DIR.iterdir()) if OUTPUT_DIR.exists() else []
    if not post_dirs:
        sys.exit(f"No post folders found in {OUTPUT_DIR}")

    wb = openpyxl.Workbook()
    wb.remove(wb.active)  # remove default sheet

    ws_users      = make_sheet(wb, 'users',            USER_COLS)
    ws_properties = make_sheet(wb, 'PropertyListing',  PROPERTY_COLS)
    ws_vehicles   = make_sheet(wb, 'VehicleListing',   VEHICLE_COLS)
    ws_classified = make_sheet(wb, 'ClassifiedListing', CLASSIFIED_COLS)
    ws_jobs       = make_sheet(wb, 'JobListing',        JOB_COLS)

    seen_users: dict[str, dict] = {}  # phone → user row
    counts = {'property': 0, 'vehicle': 0, 'classified': 0, 'job': 0, 'skipped': 0}

    for post_dir in post_dirs:
        json_path = post_dir / 'post.json'
        if not json_path.exists():
            continue

        post: dict = json.loads(json_path.read_text(encoding='utf-8'))
        content    = normalize_digits(post.get('content', '') or '')
        group      = normalize_digits(post.get('group_name', '') or '')
        post_id    = post.get('post_id', post_dir.name)

        # skip posts with almost no content
        if len(content.strip()) < 10:
            counts['skipped'] += 1
            continue

        # ── Common fields ──────────────────────────────────────────────────────
        phones     = extract_phones(content)
        phone_main = phones[0] if phones else ''
        gov_slug   = detect_governorate(group + ' ' + content)
        images_raw = post.get('images', []) or []
        images_str = ';'.join(
            str(BASE_DIR / img.replace('\\', '/'))
            for img in images_raw
            if img
        )
        reactions  = post.get('reactions')
        views_count = int(reactions) if isinstance(reactions, (int, float)) else 0
        author     = post.get('author_name', '') or ''

        # ── User ──────────────────────────────────────────────────────────────
        if phone_main and phone_main not in seen_users:
            parts = author.split(' ', 1)
            first = parts[0]
            last  = parts[1] if len(parts) > 1 else ''
            seen_users[phone_main] = {
                'phone':           phone_main,
                'email':           f"{phone_main}@barmha.com",
                'first_name':      first,
                'last_name':       last,
                'full_name':       author,
                'governorate_slug': gov_slug,
                'source_post_id':  post_id,
            }

        if not phone_main:
            counts['skipped'] += 1
            continue

        ptype = classify_post(post)
        counts[ptype] += 1

        # ── Property ──────────────────────────────────────────────────────────
        if ptype == 'property':
            price, currency = extract_price(content)
            ws_properties.append([
                post_id, phone_main,
                'offer',
                generate_title(content, post),
                content,
                detect_purpose(content),
                'residential',
                detect_property_type(content),
                '',   # address_detail – human filled
                gov_slug,
                price, currency,
                'TRUE' if detect_negotiable(content) else 'FALSE',
                'TRUE' if not price else 'FALSE',
                extract_bedrooms(content),
                extract_bathrooms(content),
                extract_area(content),
                extract_floor(content),
                '',   # furnishing
                extract_amenities(content),
                views_count,
                images_str,
            ])

        # ── Vehicle ───────────────────────────────────────────────────────────
        elif ptype == 'vehicle':
            price, currency = extract_price(content)
            ws_vehicles.append([
                post_id, phone_main,
                'offer',
                'sale' if detect_purpose(content) == 'for_sale' else 'rent',
                detect_vehicle_category(content),
                generate_title(content, post),
                content,
                extract_vehicle_make(content),
                extract_year(content),
                'used',
                price, currency,
                'TRUE' if detect_negotiable(content) else 'FALSE',
                gov_slug,
                views_count,
                images_str,
            ])

        # ── Classified ────────────────────────────────────────────────────────
        elif ptype == 'classified':
            price, currency = extract_price(content)
            ws_classified.append([
                post_id, phone_main,
                'sell',
                generate_title(content, post),
                content,
                'used_good',
                price, currency,
                'TRUE' if detect_negotiable(content) else 'FALSE',
                gov_slug,
                views_count,
                images_str,
            ])

        # ── Job ───────────────────────────────────────────────────────────────
        elif ptype == 'job':
            price, currency = extract_price(content)
            ws_jobs.append([
                post_id, phone_main,
                generate_title(content, post),
                content,
                'full_time',
                '',      # experience
                '',      # min_salary
                price if price else '',
                currency,
                gov_slug,
                views_count,
            ])

    # ── Write users sheet ──────────────────────────────────────────────────────
    for user in seen_users.values():
        ws_users.append([user[c] for c in USER_COLS])

    # ── Auto-width for image columns ───────────────────────────────────────────
    for ws in (ws_properties, ws_vehicles, ws_classified):
        if 'images' in (ws.cell(1, col).value for col in range(1, ws.max_column + 1)):
            for col in range(1, ws.max_column + 1):
                if ws.cell(1, col).value == 'images':
                    ws.column_dimensions[get_column_letter(col)].width = 60

    # ── Deduplicate all sheets by source_post_id (col A) + identical rows ─────
    def dedup_sheet(ws: openpyxl.worksheet.worksheet.Worksheet) -> int:
        """Remove duplicate rows; keeps first occurrence. Returns number removed."""
        seen_ids: set[str] = set()
        seen_rows: set[tuple] = set()
        rows_to_delete: list[int] = []
        for row in range(2, ws.max_row + 1):
            post_id = ws.cell(row, 1).value
            row_tuple = tuple(ws.cell(row, col).value for col in range(1, ws.max_column + 1))
            if (post_id and post_id in seen_ids) or row_tuple in seen_rows:
                rows_to_delete.append(row)
            else:
                if post_id:
                    seen_ids.add(post_id)
                seen_rows.add(row_tuple)
        for row in reversed(rows_to_delete):
            ws.delete_rows(row)
        return len(rows_to_delete)

    removed = {
        'users':      dedup_sheet(ws_users),
        'property':   dedup_sheet(ws_properties),
        'vehicle':    dedup_sheet(ws_vehicles),
        'classified': dedup_sheet(ws_classified),
        'job':        dedup_sheet(ws_jobs),
    }

    wb.save(EXCEL_OUT)

    total = sum(v for k, v in counts.items() if k != 'skipped')
    print(f"\nSaved: {EXCEL_OUT}")
    print(f"  Users (unique phones): {len(seen_users)}  (dupes removed: {removed['users']})")
    print(f"  PropertyListing rows : {counts['property']}  (dupes removed: {removed['property']})")
    print(f"  VehicleListing rows  : {counts['vehicle']}  (dupes removed: {removed['vehicle']})")
    print(f"  ClassifiedListing rows: {counts['classified']}  (dupes removed: {removed['classified']})")
    print(f"  JobListing rows      : {counts['job']}  (dupes removed: {removed['job']})")
    print(f"  Skipped (no content) : {counts['skipped']}")
    print(f"  Total listings       : {total}")
    print("\nReview & edit the Excel, then run:")
    print("  python manage.py seed_from_excel --excel facebook/seed_data.xlsx")


if __name__ == '__main__':
    main()
