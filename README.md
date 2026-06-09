# barmha.com

Syria's community classifieds platform — properties, vehicles, jobs, classifieds, deals, news, events, and more.

## Stack

| Layer | Technology |
|---|---|
| API | Django 5 + Django REST Framework |
| Auth | simplejwt + dj-rest-auth + django-allauth (Google / Facebook / Apple) |
| Realtime | Django Channels (WebSocket) via Daphne |
| Task queue | Celery + Redis |
| Search | Elasticsearch 8 (Arabic analyzer) |
| Cache | Redis (django-redis) |
| Images | django-imagekit (WebP) |
| i18n | django-parler (EN + AR) |
| DB | PostgreSQL 16 |
| Payments | Stripe |
| Push | FCM |
| SMS / OTP | Twilio |
| Reverse proxy | Nginx |

---

## Quick Start (Docker — full stack)

```bash
# 1. Copy and fill in secrets
cp backend/.env.example backend/.env

# 2. Build and start everything
docker compose up -d --build

# 3. Load seed data
docker compose exec web python manage.py loaddata apps/core/fixtures/governorates.json
docker compose exec web python manage.py loaddata apps/vehicles/fixtures/makes.json

# 4. Create admin user
docker compose exec web python manage.py createsuperuser
```

The API is available at **http://localhost/api/v1/**  
Admin panel: **http://localhost/admin/**

---

## Local Development (infra via Docker, Django via venv)

```bash
# Start postgres + redis + elasticsearch only
docker compose -f docker-compose.dev.yml up -d

# Activate virtualenv (Windows)
venv\Scripts\activate

# Install dependencies (first time)
pip install -r backend/requirements.txt

# Run Django dev server
cd backend
python manage.py runserver
```

Django dev server: **http://localhost:8000/**

---

## Makefile Shortcuts

```bash
make dev          # start infra only (postgres + redis + elasticsearch)
make dev-down     # stop infra

make up           # start full stack (builds image)
make down         # stop full stack
make build        # rebuild Django image
make logs         # tail all logs
make logs s=web   # tail one service
make ps           # show container status

make shell        # Django shell
make migrate      # run migrations
make superuser    # create superuser
make fixtures     # load governorates + vehicle makes
make index-es     # build Elasticsearch indices

make tools        # add Kibana (5601) + Flower (5555)
make tools-down   # stop them
```

---

## Service Ports

| Service | URL | Notes |
|---|---|---|
| API / Admin | http://localhost | via Nginx |
| Kibana | http://localhost:5601 | `make tools` to start |
| Flower | http://localhost:5555 | `make tools` to start |
| PostgreSQL | localhost:5432 | dev compose only |
| Redis | localhost:6379 | dev compose only |
| Elasticsearch | http://localhost:9200 | dev compose only |

---

## Project Structure

```
barmha/
├── backend/
│   ├── apps/
│   │   ├── accounts/       # auth, users, agencies, subscriptions
│   │   ├── core/           # governorates, notifications, search, health
│   │   ├── properties/     # real-estate listings
│   │   ├── vehicles/       # car listings, showrooms, garages, parts
│   │   ├── classifieds/    # preloved items, stores
│   │   ├── services/       # service providers
│   │   ├── jobs/           # job listings, freelancers, applications
│   │   ├── deals/          # merchant deals + coupon redemption
│   │   ├── news/           # articles, newsletter
│   │   ├── events/         # community events
│   │   ├── advertisements/ # ad banners + impression/click tracking
│   │   ├── messaging/      # WebSocket chat
│   │   ├── reviews/        # ratings across all entity types
│   │   └── moderation/     # reports, spam, IP/user blocking
│   ├── config/             # settings, urls, celery, asgi, wsgi
│   └── requirements.txt
├── nginx/nginx.conf
├── docker-compose.yml      # full production stack
├── docker-compose.dev.yml  # infra only (for local dev)
├── Dockerfile
└── Makefile
```

---

## API Documentation

Interactive docs (Swagger UI): **http://localhost/api/schema/swagger-ui/**  
ReDoc: **http://localhost/api/schema/redoc/**  
OpenAPI schema: **http://localhost/api/schema/**

---

## Environment Variables

Copy `backend/.env.example` to `backend/.env` and fill in the values.  
When running the full Docker stack, `DATABASE_URL`, `REDIS_URL`, and `ELASTICSEARCH_URL` are automatically overridden to point at the Docker service hostnames — no manual change needed.



cd backend
pip install faker
python manage.py seed_data                    # default: 15 users, 30 listings
python manage.py seed_data --flush            # clear first, then seed
python manage.py seed_data --users 30 --listings 60