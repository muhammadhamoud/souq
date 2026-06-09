# Milestone 9 — Async Infrastructure (Celery, Redis Cache, Elasticsearch, Payments)

**Depends on:** M01–M08  
**Goal:** Production-grade async task queue, Redis caching layer, full-text Arabic search via Elasticsearch, Stripe payment integration for subscriptions and promoted listings, and scheduled listing expiry.

---

## Part A — Celery & Task Queue

### Setup

```python
# config/celery.py
from celery import Celery
app = Celery("barmha")
app.config_from_object("django.conf:settings", namespace="CELERY")
app.autodiscover_tasks()
```

```python
# config/settings/base.py
CELERY_BROKER_URL    = env("REDIS_URL")
CELERY_RESULT_BACKEND = env("REDIS_URL")
CELERY_ACCEPT_CONTENT = ["json"]
CELERY_TASK_SERIALIZER = "json"
CELERY_BEAT_SCHEDULE = {
    "expire-listings-daily": {
        "task": "apps.core.tasks.expire_old_listings",
        "schedule": crontab(hour=0, minute=0),  # midnight
    },
    "send-saved-search-alerts": {
        "task": "apps.accounts.tasks.notify_saved_search_users",
        "schedule": crontab(hour=8, minute=0),  # 8am daily
    },
}
```

### Tasks to Implement

- [ ] `apps/accounts/tasks.py`
  - `send_otp_sms(phone, code)` — Twilio / SMS gateway
  - `send_welcome_email(user_id)`
  - `notify_saved_search_users()` — daily: find new listings matching each SavedSearch, notify user
- [ ] `apps/core/tasks.py`
  - `expire_old_listings()` — sets `is_active=False` where `expires_at < now`
  - `send_push_notification(user_id, title_en, title_ar, body_en, body_ar, action_url)` — FCM push + in-app Notification
- [ ] `apps/reviews/tasks.py`
  - `update_avg_rating(subject_type, subject_id)`

### docker-compose addition

```yaml
  celery:
    build: .
    command: celery -A config worker -l info
    depends_on: [db, redis]
    env_file: .env

  celery-beat:
    build: .
    command: celery -A config beat -l info --scheduler django_celery_beat.schedulers:DatabaseScheduler
    depends_on: [db, redis]
    env_file: .env
```

---

## Part B — Redis Caching

### Settings

```python
CACHES = {
    "default": {
        "BACKEND": "django_redis.cache.RedisCache",
        "LOCATION": env("REDIS_URL"),
        "OPTIONS": {"CLIENT_CLASS": "django_redis.client.DefaultClient"},
    }
}
```

### Cache Strategy

| Resource | TTL | Invalidation |
|---|---|---|
| `GET /api/v1/core/choices/` | 1 hour | On `CHOICES_REGISTRY` code change (deploy) |
| `GET /api/v1/core/governorates/` | 1 day | On Governorate save signal |
| `GET /api/v1/properties/popular-locations/` | 1 hour | On new property created |
| `GET /api/v1/news/` (first page) | 5 minutes | On NewsArticle publish |
| `GET /api/v1/deals/deal-of-day/` | 30 minutes | On Deal save |
| Prayer times by (governorate, date) | 1 day | Never (historical data) |

- [ ] Wrap the above views with `@cache_page(ttl)` or `cache.get/set` pattern
- [ ] Choices view gets `cache_page(3600)`
- [ ] `BarmhaPagination` adds `Link: rel=next` response header

---

## Part C — Elasticsearch (Full-Text & Arabic Search)

### Setup

```python
# config/settings/base.py
ELASTICSEARCH_DSL = {
    "default": {"hosts": env("ELASTICSEARCH_URL", default="http://localhost:9200")}
}
```

### Documents to Index

- [ ] `apps/properties/documents.py` — `PropertyDocument` (title_en, title_ar, description_en, description_ar, city, governorate, purpose, category, property_type, price, bedrooms, is_active, is_featured)
- [ ] `apps/vehicles/documents.py` — `VehicleDocument` (make_name, model_name, trim, year, fuel_type, body_style, price, is_active)
- [ ] `apps/classifieds/documents.py` — `ClassifiedDocument` (title_en, title_ar, category_name, price, is_active)
- [ ] `apps/jobs/documents.py` — `JobDocument` (title_en, title_ar, company_name, job_type, location, is_active)
- [ ] `apps/news/documents.py` — `NewsDocument` (title_en, title_ar, summary_en, summary_ar, is_published)

### Arabic Analyzer

```python
# In each document, use custom analyzer:
class PropertyDocument(Document):
    title_ar = fields.TextField(analyzer="arabic")
    description_ar = fields.TextField(analyzer="arabic")
```

### Search Endpoint

- [ ] `GET /api/v1/core/search/?q=<query>&section=properties&page=1` — cross-section search using Elasticsearch multi-match on EN+AR fields
- [ ] Falls back to Django ORM `SearchFilter` if Elasticsearch is unavailable

### Management Command

- [ ] `python manage.py search_index --rebuild` — rebuilds all indices

---

## Part D — Payments (Stripe)

### Setup

```python
STRIPE_SECRET_KEY      = env("STRIPE_SECRET_KEY")
STRIPE_PUBLISHABLE_KEY = env("STRIPE_PUBLISHABLE_KEY")
STRIPE_WEBHOOK_SECRET  = env("STRIPE_WEBHOOK_SECRET")
```

### Models (add to `apps/accounts/models.py`)

- [ ] `StripeCustomer` — OneToOne to User, stripe_customer_id
- [ ] `PaymentIntent` — FK to User, FK to Subscription (nullable), amount, currency, stripe_pi_id, status

### Views (`apps/accounts/views.py`)

- [ ] `POST /api/v1/auth/payments/create-intent/` — creates Stripe PaymentIntent, returns `client_secret`
- [ ] `POST /api/v1/auth/payments/webhook/` — handles Stripe webhooks (`payment_intent.succeeded` → activate subscription)
- [ ] `GET /api/v1/auth/payments/history/`

### Promoted Listing Payment

- [ ] `POST /api/v1/properties/<pk>/promote/` — creates PaymentIntent for promotion fee; on success sets `is_promoted=True`, sets expiry
- [ ] Same pattern for vehicles, classifieds, services

### Webhook Security

- [ ] Verify `Stripe-Signature` header using `stripe.Webhook.construct_event()`
- [ ] Return 400 for invalid signature

---

## Part E — Rate Limiting & Throttling

```python
# config/settings/base.py
REST_FRAMEWORK = {
    ...
    "DEFAULT_THROTTLE_CLASSES": [
        "rest_framework.throttling.AnonRateThrottle",
        "rest_framework.throttling.UserRateThrottle",
    ],
    "DEFAULT_THROTTLE_RATES": {
        "anon": "100/day",
        "user": "1000/day",
        "listing_create": "10/hour",
        "otp_request": "3/hour",
    },
}
```

- [ ] Custom `ListingCreateThrottle` (10/hour per user)
- [ ] `OTPThrottle` (3 per phone per hour — enforced in view, not DRF throttle)
- [ ] Apply `throttle_classes` per view that needs stricter limits

---

## Acceptance Criteria

- `celery -A config worker` starts and processes tasks from the queue
- Celery Beat triggers `expire_old_listings` at midnight; listings past `expires_at` become inactive
- `GET /api/v1/core/choices/` is served from Redis cache after first request
- `GET /api/v1/core/search/?q=شقة&section=properties` returns Arabic-matched results
- `POST /api/v1/auth/payments/create-intent/` returns a valid Stripe `client_secret`
- Stripe webhook `payment_intent.succeeded` activates the corresponding subscription
- Anonymous user hitting 101 requests/day receives 429
