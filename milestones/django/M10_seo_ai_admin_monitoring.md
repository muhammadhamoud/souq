# Milestone 10 — SEO, AI/AEO, Admin Panel & Monitoring

**Depends on:** M01–M09  
**Goal:** Production hardening — sitemaps, robots.txt, llms.txt, GPT Actions manifest, Sentry error tracking, structured logging, custom Django admin, and the health check endpoint.

---

## Part A — SEO (Django Side)

### Sitemaps

- [ ] `apps/properties/sitemaps.py` — `PropertySitemap` (active listings, changefreq=daily, priority=0.8, URL: `/en/properties/<pk>/`)
- [ ] `apps/vehicles/sitemaps.py` — `VehicleSitemap` (same pattern)
- [ ] `apps/classifieds/sitemaps.py` — `ClassifiedSitemap`
- [ ] `apps/jobs/sitemaps.py` — `JobSitemap`
- [ ] `apps/news/sitemaps.py` — `NewsSitemap` (is_published=True, priority=1.0, changefreq=hourly)
- [ ] `apps/news/sitemaps.py` — `GoogleNewsSitemap` (only last 2 days of articles with news metadata)
- [ ] All registered in `config/urls.py`:
  ```python
  path("sitemap.xml", sitemap, {"sitemaps": {…}})
  path("sitemap-news.xml", sitemap, {"sitemaps": {"news": GoogleNewsSitemap}})
  ```

### SEO Mixin on Listing Models

- [ ] Add `SeoMixin` (abstract model) to `PropertyListing`, `VehicleListing`, `NewsArticle`:
  ```python
  class SeoMixin(models.Model):
      meta_title       = models.CharField(max_length=70, blank=True)
      meta_description = models.CharField(max_length=160, blank=True)
      og_image         = models.ImageField(upload_to="seo/og/", blank=True, null=True)
      class Meta:
          abstract = True
  ```
  These fields are exposed by their respective detail serializers.

### Crawl-budget Header

- [ ] `BarmhaPagination` adds `Link: <next_url>; rel="next"` header to paginated responses

### robots.txt

```
User-agent: *
Allow: /

User-agent: GPTBot
Allow: /en/
Allow: /ar/
Allow: /api/v1/properties/
Allow: /api/v1/vehicles/
Allow: /api/v1/classifieds/
Allow: /api/v1/jobs/
Allow: /api/v1/news/
Allow: /api/v1/events/
Allow: /api/v1/deals/
Disallow: /api/v1/auth/
Disallow: /admin/

User-agent: ClaudeBot
Allow: /
Disallow: /admin/
Disallow: /api/v1/auth/

User-agent: PerplexityBot
Allow: /
Disallow: /admin/
Disallow: /api/v1/auth/

Sitemap: https://www.barmha.com/sitemap.xml
Sitemap: https://www.barmha.com/sitemap-news.xml
```

---

## Part B — AI/AEO Endpoints

### `GET /llms.txt`

- [ ] Plain-text Markdown served by `apps/core/views.llms_txt`
- Content: site overview, all API endpoints with example filter queries, language support note, Syria location context

### `GET /llms-full.txt` (optional)

- [ ] Extended version with full schema description

### `GET /.well-known/ai-plugin.json`

- [ ] GPT Actions manifest — name, description_for_model, `"auth": {"type": "none"}`, OpenAPI URL pointing to `/api/schema/`

### `ai_summary` Field on Serializers

- [ ] Add `ai_summary = serializers.SerializerMethodField()` to list serializers for: PropertyListing, VehicleListing, JobListing
- [ ] Returns a single plain-English sentence assembling all key fields (type, location, price, specs)

### RSS/Atom Feeds

- [ ] `GET /feeds/news/` — `LatestNewsFeed` (already in M07, link here from llms.txt)
- [ ] `GET /feeds/deals/` — `LatestDealsFeed`
- [ ] Both feeds discoverable via `<link rel="alternate">` in the Angular SSR base template

---

## Part C — Django Admin Customisation

### General

- [ ] `admin.site.site_header = "barmha.com Admin"`
- [ ] `admin.site.site_title  = "barmha Admin"`

### Per-App Admin

- [ ] **accounts**: UserAdmin with `list_display` = user_type, is_verified, phone; filter by user_type; inline for Subscription
- [ ] **properties**: `PropertyListingAdmin` with inline PropertyImage; search by title; filter by purpose, category, is_active, is_featured; action: "Mark as featured"
- [ ] **vehicles**: `VehicleListingAdmin`; inline VehicleImage; filter by listing_type, category, make
- [ ] **news**: `NewsArticleAdmin`; `prepopulated_fields = {"slug": ("title",)}`; action: "Publish selected articles"
- [ ] **moderation**: `ReportAdmin` with bulk "Mark as reviewed" action; `SpamPatternAdmin`; `BlockedIPAdmin`
- [ ] **advertisements**: `AdBannerAdmin` with read-only impressions/clicks fields and CTR column

---

## Part D — Logging & Monitoring

### Sentry

```python
import sentry_sdk
from sentry_sdk.integrations.django import DjangoIntegration
from sentry_sdk.integrations.celery import CeleryIntegration

sentry_sdk.init(
    dsn=env("SENTRY_DSN"),
    integrations=[DjangoIntegration(), CeleryIntegration()],
    traces_sample_rate=0.1,
    send_default_pii=False,
)
```

- [ ] Add to `config/settings/production.py`
- [ ] `SENTRY_DSN` in `.env`

### Structured JSON Logging

```python
# config/settings/base.py
LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {
        "json": {"()": "pythonjsonlogger.jsonlogger.JsonFormatter",
                 "format": "%(asctime)s %(levelname)s %(name)s %(message)s"}
    },
    "handlers": {
        "console": {"class": "logging.StreamHandler", "formatter": "json"}
    },
    "root": {"handlers": ["console"], "level": "INFO"},
    "loggers": {
        "django": {"handlers": ["console"], "level": "WARNING", "propagate": False},
        "apps":   {"handlers": ["console"], "level": "INFO",    "propagate": False},
    },
}
```

### Health Check (`GET /api/v1/core/health/`)

```python
@api_view(["GET"])
@permission_classes([AllowAny])
def health_check(request):
    checks = {"status": "ok", "db": "ok", "redis": "ok"}
    try:
        from django.db import connection
        connection.ensure_connection()
    except Exception:
        checks["db"] = "error"
    try:
        from django.core.cache import cache
        cache.set("health", "1", 5)
    except Exception:
        checks["redis"] = "error"
    status_code = 200 if all(v == "ok" for v in checks.values()) else 503
    return Response(checks, status=status_code)
```

---

## Part E — Deployment Notes

### Gunicorn + Daphne

```bash
# WSGI (HTTP)
gunicorn config.wsgi:application --workers 4 --bind 0.0.0.0:8000

# ASGI (WebSocket + HTTP/2)
daphne config.asgi:application --port 8001
```

### Nginx Config (outline)

```nginx
location /api/ { proxy_pass http://django:8000; }
location /ws/  { proxy_pass http://daphne:8001; proxy_http_version 1.1; upgrade $http_upgrade; }
location /     { proxy_pass http://node_ssr:4000; }  # Angular SSR
```

### Environment Variables Required

```ini
SECRET_KEY=
DATABASE_URL=postgres://barmha:barmha@db:5432/barmha
REDIS_URL=redis://redis:6379/0
ELASTICSEARCH_URL=http://elasticsearch:9200
STRIPE_SECRET_KEY=
STRIPE_PUBLISHABLE_KEY=
STRIPE_WEBHOOK_SECRET=
SENTRY_DSN=
AWS_ACCESS_KEY_ID=
AWS_SECRET_ACCESS_KEY=
AWS_STORAGE_BUCKET_NAME=
FCM_PROJECT_ID=
FCM_SERVER_KEY=
GOOGLE_CLIENT_ID=
GOOGLE_CLIENT_SECRET=
FACEBOOK_APP_ID=
FACEBOOK_APP_SECRET=
APPLE_CLIENT_ID=
APPLE_KEY_ID=
APPLE_TEAM_ID=
APPLE_PRIVATE_KEY=
```

---

## Acceptance Criteria

- `GET /sitemap.xml` returns valid XML with property, vehicle, and news URLs
- `GET /sitemap-news.xml` contains only articles from the last 2 days
- `GET /robots.txt` allows GPTBot, ClaudeBot, PerplexityBot
- `GET /llms.txt` returns plain-text Markdown describing all API endpoints
- `GET /.well-known/ai-plugin.json` is valid JSON that references the OpenAPI schema
- Sentry receives a test error event from production settings
- `GET /api/v1/core/health/` returns 503 when DB is unreachable
- Admin login works; property listing has inline images; "Mark as featured" bulk action works
