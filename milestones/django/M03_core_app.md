# Milestone 3 — Core App (Locations, Choices, Prayer Times, Settings)

**Depends on:** M01  
**Goal:** The shared infrastructure layer that all other apps depend on — location hierarchy for all 14 Syrian governorates, translatable choices metadata endpoint, prayer times, site settings, and contact form.

---

## Deliverables

### Models (`apps/core/models.py`)

- [ ] `Governorate` — `TranslatableModel`; fields: `slug` (14 choices), `translations.name`, `is_active`, `order`
- [ ] `Location` — `TranslatableModel`; FK to Governorate; fields: `translations.city`, `translations.area`, `latitude`, `longitude`, `is_popular`
- [ ] `PrayerTime` — FK to Governorate, date, fajr/sunrise/dhuhr/asr/maghrib/isha; unique on (governorate, date)
- [ ] `SiteSettings` — key/value store for admin-editable config
- [ ] `ContactMessage` — name, email, phone, subject, message, `is_read`
- [ ] `Notification` — `TranslatableModel`; recipient (FK User), `notif_type`, `action_url`, `is_read`
- [ ] `FCMDevice` — user, token (unique), platform (android/ios/web), `is_active`

### Choices Registry (`apps/core/choices.py`)

Single source of truth for all translatable choice fields used by every app.
Must include:

- [ ] `property_purpose` (for_rent / for_sale)
- [ ] `property_category` (residential / commercial / international)
- [ ] `furnishing` (fully_furnished / semi_furnished / unfurnished / fitted / unfitted)
- [ ] `contract_type` (annual / less_1yr / more_1yr / monthly)
- [ ] `vehicle_fuel_type` (petrol / diesel / electric / hybrid / gas)
- [ ] `vehicle_gear_type` (automatic / manual / semi_auto)
- [ ] `vehicle_body_style` (suv / sedan / hatchback / coupe / pickup / van / convertible)
- [ ] `vehicle_condition` (brand_new / used)
- [ ] `user_type` (individual / agent / agency / company / freelancer / merchant)
- [ ] `governorate` (all 14 Syrian governorates, EN + AR labels)
- [ ] `currency` (SYP / USD with symbol)

### Fixture (`apps/core/fixtures/governorates.json`)

- [ ] All 14 governorates with `slug`, `name_en`, `name_ar`, `order`
- [ ] Loaded via `python manage.py loaddata governorates.json`

### Views & URLs (`apps/core/urls.py`)

- [ ] `GET /api/v1/core/choices/` — returns full `CHOICES_REGISTRY` (AllowAny, no auth required)
- [ ] `GET /api/v1/core/governorates/` — list of all active governorates (both languages)
- [ ] `GET /api/v1/core/locations/?governorate=damascus` — filterable location list
- [ ] `GET /api/v1/core/prayer-times/?governorate=damascus&date=2026-05-23`
- [ ] `POST /api/v1/core/contact/` — saves a ContactMessage
- [ ] `GET /api/v1/core/health/` — `{"status": "ok", "db": "ok", "redis": "ok"}`
- [ ] `GET /api/v1/core/settings/` — public site settings (admin sets keys)
- [ ] `GET /api/v1/core/notifications/` — authenticated user's notifications
- [ ] `GET /api/v1/core/notifications/unread-count/`
- [ ] `POST /api/v1/core/notifications/mark-all-read/`
- [ ] `POST /api/v1/core/notifications/<pk>/read/`
- [ ] `POST /api/v1/core/devices/register/` — save FCM token
- [ ] `DELETE /api/v1/core/devices/unregister/`
- [ ] `GET /llms.txt` — plain-text Markdown LLM site summary (AllowAny)
- [ ] `GET /.well-known/ai-plugin.json` — GPT Actions manifest (AllowAny)
- [ ] `GET /robots.txt` — crawler rules

### Celery Task (`apps/core/tasks.py`)

- [ ] `send_push_notification(user_id, title_en, title_ar, body_en, body_ar, action_url)` — saves bilingual Notification + sends FCM push to all user's devices

---

## Syria Governorates Reference

| Slug | EN | AR |
|---|---|---|
| `damascus` | Damascus | دمشق |
| `rif_dimashq` | Rural Damascus | ريف دمشق |
| `aleppo` | Aleppo | حلب |
| `homs` | Homs | حمص |
| `hama` | Hama | حماة |
| `latakia` | Latakia | اللاذقية |
| `tartus` | Tartus | طرطوس |
| `idlib` | Idlib | إدلب |
| `deir_ezzor` | Deir ez-Zor | دير الزور |
| `hasakah` | Al-Hasakah | الحسكة |
| `raqqa` | Raqqa | الرقة |
| `daraa` | Daraa | درعا |
| `suwayda` | As-Suwayda | السويداء |
| `quneitra` | Quneitra | القنيطرة |

---

## Acceptance Criteria

- `GET /api/v1/core/choices/` returns all choice sets with `value`, `label_en`, `label_ar`
- `GET /api/v1/core/governorates/` returns exactly 14 items after fixture is loaded
- `GET /api/v1/core/health/` returns 200 with db and redis status
- `GET /llms.txt` returns plain text with content-type `text/plain; charset=utf-8`
- `GET /.well-known/ai-plugin.json` returns valid JSON manifest
- Prayer time query by governorate + date returns correct fields
