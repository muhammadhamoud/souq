# barmha.com — Django Backend Milestones

**Stack:** Django 6 + DRF + PostgreSQL 15 + Redis 7 + Celery + Elasticsearch + Channels  
**Location:** Syria — 14 Governorates — Currencies: SYP / USD  
**Languages:** Arabic (default) + English — all content models use `django-parler`

---

## Milestone Map

| # | Milestone | Depends On | Key Deliverables |
|---|---|---|---|
| [M01](M01_project_setup.md) | Project Setup & Infrastructure | — | Docker, settings, all app dirs, health check, Swagger |
| [M02](M02_accounts_auth.md) | Accounts & Authentication | M01 | User model, JWT, social auth (Google/FB/Apple), OTP, subscriptions, favourites |
| [M03](M03_core_app.md) | Core App | M01 | 14 Governorates, Locations, Choices endpoint, Prayer times, Notifications, llms.txt |
| [M04](M04_properties_app.md) | Properties App | M02, M03 | Property listings, agents, agencies, education directory, sitemap |
| [M05](M05_vehicles_app.md) | Vehicles App | M02, M03 | Cars/motorbikes/boats, makes & models, showrooms, garages, parts |
| [M06](M06_classifieds_services_jobs.md) | Classifieds, Services & Jobs | M02, M03 | Buy/sell items, service providers, job board, freelancers — all bilingual |
| [M07](M07_deals_news_events_ads.md) | Deals, News, Events & Ads | M02, M03 | Merchant deals, news articles, events, banner ad system, RSS feeds |
| [M08](M08_messaging_reviews_moderation.md) | Messaging, Reviews & Moderation | M02, M03 | WebSocket chat, star ratings, reports, spam detection, IP blocking |
| [M09](M09_async_infrastructure.md) | Async Infrastructure | M01–M08 | Celery tasks, Redis cache, Elasticsearch Arabic search, Stripe payments, throttling |
| [M10](M10_seo_ai_admin_monitoring.md) | SEO, AI/AEO, Admin & Monitoring | M01–M09 | Sitemaps, robots.txt, GPT Actions, Sentry, structured logging, admin customisation |
| [M11](M11_image_optimization.md) | Image Optimization | M01 | WebP conversion, 4 thumbnail sizes (card/detail/og/thumb), upload validation, S3+CDN, auto-cleanup |

---

## Recommended Build Order

```
M01 → M11 (image pipeline — apply to all subsequent apps)
 ↓
M02 → M03 → M04
                 ↓
            M05  M06  M07  M08   (parallel — no inter-dependency)
                 ↓
                M09
                 ↓
                M10
```

**M11 must be implemented before any image-uploading model is written** (M02 avatar, M04 properties, M05 vehicles, etc.) — retrofitting is much harder than starting with `ProcessedImageField`.  
Start M04–M08 only after M02 and M03 are complete (they all depend on User and Location models).  
M09 can be threaded in as each app lands — Celery tasks can be added per app.  
M10 is last because it integrates across all apps (sitemaps, admin, monitoring).

---

## i18n Rule (applies to all content apps)

All free-text fields (title, description, name, bio) use `django-parler`:
```python
class MyModel(TranslatableModel):
    translations = TranslatedFields(
        title = models.CharField(max_length=300),
    )
```
API response always returns both languages:
```json
{"translations": {"en": {"title": "..."}, "ar": {"title": "..."}}}
```
Choice/enum fields (purpose, fuel_type, etc.) use the `GET /api/v1/core/choices/` registry — keys are stored in the DB, labels are resolved client-side in Angular.

---

## Key API Prefixes

| Prefix | App |
|---|---|
| `/api/v1/auth/` | accounts |
| `/api/v1/properties/` | properties |
| `/api/v1/vehicles/` | vehicles |
| `/api/v1/classifieds/` | classifieds |
| `/api/v1/services/` | services |
| `/api/v1/jobs/` | jobs |
| `/api/v1/deals/` | deals |
| `/api/v1/news/` | news |
| `/api/v1/events/` | events |
| `/api/v1/ads/` | advertisements |
| `/api/v1/core/` | core |
| `/api/v1/messaging/` | messaging |
| `/api/v1/reviews/` | reviews |
| `/api/v1/moderation/` | moderation |
| `/api/schema/` | drf-spectacular (auto) |


## migrations
python manage.py loaddata apps/core/fixtures/governorates.json
python manage.py loaddata apps/vehicles/fixtures/makes.json

manage.py changepassword admin