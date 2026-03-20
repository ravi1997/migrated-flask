# Makefile - RIDP Auto-generated for migrated-flask
APP_NAME := migrated-flask

.PHONY: up down logs build shell ps bootstrap

up:
	docker compose up -d

down:
	docker compose down

logs:
	docker compose logs -f migrated_flask

build:
	docker compose build --no-cache

shell:
	docker compose exec migrated_flask sh

ps:
	docker compose ps

bootstrap:
	docker compose run --rm bootstrap

restart:
	docker compose restart migrated_flask
