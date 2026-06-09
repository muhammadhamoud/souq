# barmha.com — Docker convenience targets
# Usage: make <target>

.PHONY: help dev dev-down up down build logs ps shell migrate superuser \
        index-es fixtures tools tools-down

help:
	@echo ""
	@echo "  dev          Start infra only (postgres + redis + elasticsearch)"
	@echo "  dev-down     Stop infra"
	@echo ""
	@echo "  up           Start full stack (build if needed)"
	@echo "  down         Stop full stack"
	@echo "  build        Rebuild Django image"
	@echo "  logs         Tail all logs  (logs s=web  for one service)"
	@echo "  ps           Show container status"
	@echo ""
	@echo "  shell        Django shell inside web container"
	@echo "  migrate      Run migrations inside web container"
	@echo "  superuser    Create superuser inside web container"
	@echo "  fixtures     Load governorates + vehicle makes"
	@echo "  index-es     Build Elasticsearch indices"
	@echo ""
	@echo "  tools        Start Kibana + Flower (on top of full stack)"
	@echo "  tools-down   Stop Kibana + Flower"
	@echo ""

# ── Development (infra only) ──────────────────────────────────────────────────
dev:
	docker compose -f docker-compose.dev.yml up -d

dev-down:
	docker compose -f docker-compose.dev.yml down

# ── Full stack ────────────────────────────────────────────────────────────────
up:
	docker compose up -d --build

down:
	docker compose down

build:
	docker compose build

logs:
	docker compose logs -f $(s)

ps:
	docker compose ps

# ── Django management ─────────────────────────────────────────────────────────
shell:
	docker compose exec web python manage.py shell

migrate:
	docker compose exec web python manage.py migrate --noinput

superuser:
	docker compose exec web python manage.py createsuperuser

fixtures:
	docker compose exec web python manage.py loaddata apps/core/fixtures/governorates.json
	docker compose exec web python manage.py loaddata apps/vehicles/fixtures/makes.json

index-es:
	docker compose exec web python manage.py search_index --rebuild -f

# ── Optional tools (Kibana + Flower) ─────────────────────────────────────────
tools:
	docker compose --profile tools up -d kibana flower

tools-down:
	docker compose --profile tools down kibana flower
