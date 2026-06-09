"""
export.py
=========
Reads all post.json files from the output/ directory and writes an Excel
workbook with properly typed price and area columns.

Rules applied to the `price` and `area` columns:
  - Arabic-Indic (٠–٩) and Persian (۰–۹) digits → Western digits (0–9)
  - Purely numeric result → stored as a number (int/float) in the cell
  - Mixed text+number → stored as text with digits already converted
  - "الف" / "ألف"  after a number → × 1,000
  - "مليون"         after a number → × 1,000,000

Usage:
    python export.py              # reads output/, writes output/posts.xlsx
    python export.py --dir output
"""

import json
import re
import sys
import argparse
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

# ── Arabic/Persian → Western digit map ───────────────────────────────────────
_DIGIT_TABLE = str.maketrans(
    "٠١٢٣٤٥٦٧٨٩"   # Arabic-Indic
    "۰۱۲۳۴۵۶۷۸۹",  # Persian
    "0123456789"
    "0123456789",
)

def normalize_digits(text: str) -> str:
    """Replace Arabic-Indic and Persian digits with Western digits."""
    return text.translate(_DIGIT_TABLE) if text else text


def to_cell_value(raw: str):
    """
    Convert a string to int/float if purely numeric, otherwise return the
    string with Arabic/Persian digits already replaced.
    """
    s = normalize_digits(raw or "").strip()
    if not s:
        return None
    try:
        n = float(s.replace(",", "").replace("،", ""))
        return int(n) if n.is_integer() else n
    except ValueError:
        return s


# ── Number pattern (works on already-normalised text) ────────────────────────
_N = r"\d[\d,،\.]*"   # one or more western digits, commas, dots


# ── Price extraction ──────────────────────────────────────────────────────────
#  Ordered by specificity: most specific first.
_PRICE_RE = [
    # "250 مليون" / "٢٥٠مليون"
    (re.compile(rf"({_N})\s*مليون\b", re.U),           1_000_000),
    # "50 الف" / "50الف" / "50 ألف" / "50k"
    (re.compile(rf"({_N})\s*(?:الف|ألف|k)\b", re.U | re.I), 1_000),
    # "800$" / "800 $" / "800 دولار" / "$ 800"
    (re.compile(rf"({_N})\s*(?:\$|دولار)\b", re.U),    1),
    (re.compile(rf"\$\s*({_N})",             re.U),    1),
    # preceded by price keywords: السعر / بسعر / المطلوب / ثمن / بـ
    (re.compile(rf"(?:السعر|بسعر|المطلوب|ثمن)\s*:?\s*({_N})", re.U), 1),
    (re.compile(rf"\bب\s*({_N})\s*(?=الف|ألف|مليون)",  re.U), 1),  # "ب50 الف"
]

def extract_price(content: str):
    """Return price as int/float, or None if not found."""
    if not content:
        return None
    text = normalize_digits(content)
    for pattern, multiplier in _PRICE_RE:
        m = pattern.search(text)
        if m:
            raw = m.group(1).replace("،", "").replace(",", "")
            try:
                val = float(raw) * multiplier
                return int(val) if val.is_integer() else val
            except ValueError:
                continue
    return None


# ── Area extraction ───────────────────────────────────────────────────────────
_AREA_RE = [
    # "مساحة: 230 م" / "مساحه 60متر" / "المساحة الكلية: 500 م مربع"
    re.compile(
        rf"مساح[ةه]\s*(?:الكلية|الإجمالية|الاجمالية|الأرض)?\s*[:\s]\s*({_N})"
        rf"\s*(?:م\b|متر\b|م مربع|m\b)",
        re.U | re.I,
    ),
    # ".400 متر"  (Arabic full-stop before number)
    re.compile(rf"[.،]\s*({_N})\s*(?:م\b|متر\b|م مربع|m\b)", re.U | re.I),
    # standalone "500 متر" / "500م"
    re.compile(rf"({_N})\s*(?:م\b|متر\b|م مربع|m²)", re.U | re.I),
    # dunums: "6 دنم" / "3 دونم"
    re.compile(rf"({_N})\s*(?:دنم\b|دونم\b|dunum)", re.U | re.I),
]

def extract_area(content: str):
    """Return area as int/float, or None if not found."""
    if not content:
        return None
    text = normalize_digits(content)
    for pattern in _AREA_RE:
        m = pattern.search(text)
        if m:
            raw = m.group(1).replace("،", "").replace(",", "")
            try:
                val = float(raw)
                # Sanity check: areas between 5 and 100,000 m² make sense
                if 5 <= val <= 100_000:
                    return int(val) if val.is_integer() else val
            except ValueError:
                continue
    return None


# ── Excel export ──────────────────────────────────────────────────────────────
COLUMNS = [
    ("post_id",      "Post ID",        22),
    ("group_name",   "Group",          30),
    ("author_name",  "Author",         24),
    ("author_url",   "Author URL",     36),
    ("content",      "Content",        65),
    ("price",        "Price",          16),
    ("area",         "Area (m²)",      14),
    ("reactions",    "Reactions",      18),
    ("comments",     "Comments",       14),
    ("shares",       "Shares",         12),
    ("post_url",     "Post URL",       36),
    ("images",       "Images",         40),
    ("scraped_at",   "Scraped At",     24),
]


def export_excel(output_dir: str = "output") -> str | None:
    try:
        import openpyxl
        from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
        from openpyxl.utils import get_column_letter
    except ImportError:
        print("[!] openpyxl not installed.  Run: pip install openpyxl")
        sys.exit(1)

    out = Path(output_dir)
    rows = []

    for post_dir in sorted(out.iterdir()):
        pf = post_dir / "post.json"
        if not pf.exists():
            continue
        try:
            data = json.loads(pf.read_text(encoding="utf-8"))
        except Exception as e:
            print(f"  [!] Skipping {pf}: {e}")
            continue

        content  = data.get("content") or ""
        images   = data.get("images") or []

        rows.append({
            "post_id"    : data.get("post_id", ""),
            "group_name" : normalize_digits(data.get("group_name") or ""),
            "author_name": normalize_digits(data.get("author_name") or ""),
            "author_url" : data.get("author_url") or "",
            "content"    : normalize_digits(content),
            "price"      : extract_price(content),
            "area"       : extract_area(content),
            "reactions"  : to_cell_value(data.get("reactions") or ""),
            "comments"   : to_cell_value(data.get("comments") or ""),
            "shares"     : to_cell_value(data.get("shares") or ""),
            "post_url"   : data.get("post_url") or "",
            "images"     : " | ".join(images),
            "scraped_at" : data.get("scraped_at") or "",
        })

    if not rows:
        print(f"[!] No posts found in {output_dir}")
        return None

    # ── Build workbook ────────────────────────────────────────────────────────
    wb  = openpyxl.Workbook()
    ws  = wb.active
    ws.title = "Posts"
    ws.sheet_view.rightToLeft = True   # RTL sheet for Arabic content

    HDR_FILL = PatternFill("solid", fgColor="1F4E79")
    HDR_FONT = Font(bold=True, color="FFFFFF", size=11)
    NUM_FILL = PatternFill("solid", fgColor="EBF3FB")
    thin     = Side(style="thin", color="AAAAAA")
    border   = Border(left=thin, right=thin, bottom=thin, top=thin)

    # Header
    for col_idx, (key, label, _) in enumerate(COLUMNS, 1):
        c = ws.cell(row=1, column=col_idx, value=label)
        c.fill   = HDR_FILL
        c.font   = HDR_FONT
        c.border = border
        c.alignment = Alignment(horizontal="center", vertical="center")

    # Data rows
    for row_idx, post in enumerate(rows, 2):
        for col_idx, (key, label, _) in enumerate(COLUMNS, 1):
            val = post.get(key)
            c   = ws.cell(row=row_idx, column=col_idx, value=val)
            c.border = border

            if key == "content":
                c.alignment = Alignment(
                    horizontal="right", vertical="top",
                    wrap_text=True, readingOrder=2,  # RTL
                )
            elif key in ("price", "area"):
                c.alignment = Alignment(horizontal="center")
                if isinstance(val, (int, float)):
                    c.fill = NUM_FILL
                    if key == "price":
                        c.number_format = '#,##0'
                    else:
                        c.number_format = '#,##0'
            elif key in ("group_name", "author_name"):
                c.alignment = Alignment(horizontal="right", readingOrder=2)
            else:
                c.alignment = Alignment(horizontal="left", vertical="top")

    # Column widths
    for col_idx, (key, label, width) in enumerate(COLUMNS, 1):
        ws.column_dimensions[get_column_letter(col_idx)].width = width

    # Row heights — taller for content rows
    ws.row_dimensions[1].height = 22
    for row_idx in range(2, len(rows) + 2):
        ws.row_dimensions[row_idx].height = 60

    ws.freeze_panes = "A2"

    # Auto-filter on the header row
    ws.auto_filter.ref = ws.dimensions

    xlsx_path = out / "posts.xlsx"
    wb.save(str(xlsx_path))
    return str(xlsx_path)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Export scraped posts to Excel")
    parser.add_argument("--dir", default="output", help="Output directory (default: output)")
    args = parser.parse_args()

    print(f"[*] Reading posts from '{args.dir}' ...")
    path = export_excel(args.dir)
    if path:
        n = sum(1 for p in Path(args.dir).glob("*/post.json"))
        print(f"[✓] Exported {n} posts → {path}")
