# Milestone 1 — Project Setup & Core Infrastructure

**Goal:** Bootstrapped Django project running locally with Docker, PostgreSQL, Redis, and all third-party packages installed.

---

claude --dangerously-skip-permissions

## Deliverables

- [ ] Django project scaffold (`barmha/` directory with `manage.py`)
- [ ] `config/settings/base.py`, `development.py`, `production.py`
- [ ] `config/urls.py` with all app route prefixes wired up (empty includes OK)
- [ ] `config/wsgi.py` + `config/asgi.py`
- [ ] `requirements.txt` with pinned versions
- [ ] `.env.example` file
- [ ] `docker-compose.yml` (Django + PostgreSQL 15 + Redis 7)
- [ ] `Dockerfile`
- [ ] All 11 app directories created under `apps/`
- [ ] Health-check endpoint at `GET /api/v1/core/health/`
- [ ] `drf-spectacular` Swagger UI at `/api/schema/swagger-ui/`
- [ ] `whitenoise` serving static files
- [ ] CORS configured for `localhost:4200` in development

---

## Packages to Install

```
Django>=6.0
djangorestframework>=3.15
djangorestframework-simplejwt
django-filter
django-cors-headers
Pillow
django-storages[s3]
celery[redis]
redis
psycopg2-binary
django-environ
gunicorn
whitenoise
drf-spectacular
django-parler
django-parler-rest
elasticsearch-dsl>=8.0
channels
channels-redis
stripe
sentry-sdk[django]
python-json-logger
```

---

## Key Settings (base.py)

```python
AUTH_USER_MODEL = "accounts.User"

INSTALLED_APPS = [
    # django builtins …
    "rest_framework",
    "rest_framework_simplejwt",
    "django_filters",
    "corsheaders",
    "storages",
    "drf_spectacular",
    "parler",
    # local apps
    "apps.accounts",
    "apps.properties",
    "apps.vehicles",
    "apps.classifieds",
    "apps.services",
    "apps.jobs",
    "apps.deals",
    "apps.news",
    "apps.events",
    "apps.advertisements",
    "apps.core",
]

REST_FRAMEWORK = {
    "DEFAULT_AUTHENTICATION_CLASSES": ["rest_framework_simplejwt.authentication.JWTAuthentication"],
    "DEFAULT_PERMISSION_CLASSES": ["rest_framework.permissions.IsAuthenticatedOrReadOnly"],
    "DEFAULT_FILTER_BACKENDS": [
        "django_filters.rest_framework.DjangoFilterBackend",
        "rest_framework.filters.SearchFilter",
        "rest_framework.filters.OrderingFilter",
    ],
    "DEFAULT_PAGINATION_CLASS": "rest_framework.pagination.PageNumberPagination",
    "PAGE_SIZE": 30,
    "DEFAULT_SCHEMA_CLASS": "drf_spectacular.openapi.AutoSchema",
}

PARLER_LANGUAGES = {
    None: ({"code": "en"}, {"code": "ar"}),
    "default": {"fallback": "ar", "hide_untranslated": False},
}
LANGUAGE_CODE = "ar"
LANGUAGES = [("en", "English"), ("ar", "Arabic")]
```

---

## docker-compose.yml (outline)

```yaml
services:
  db:
    image: postgres:15
    environment:
      POSTGRES_DB: barmha
      POSTGRES_USER: barmha
      POSTGRES_PASSWORD: barmha

  redis:
    image: redis:7-alpine

  web:
    build: .
    command: python manage.py runserver 0.0.0.0:8000
    volumes:
      - .:/app
    ports:
      - "8000:8000"
    depends_on:
      - db
      - redis
    env_file:
      - .env
```

---

## Acceptance Criteria

- `docker-compose up` starts without errors
- `GET http://localhost:8000/api/v1/core/health/` returns `{"status": "ok"}`
- `GET http://localhost:8000/api/schema/swagger-ui/` renders the Swagger UI
- `python manage.py migrate` runs with zero errors
- `python manage.py createsuperuser` works
