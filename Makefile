.PHONY: help install test run docker-up docker-down migrate

help:
	@echo "Available commands:"
	@echo "  make install     - Install dependencies"
	@echo "  make test        - Run tests"
	@echo "  make run         - Run development server"
	@echo "  make docker-up   - Start Docker containers"
	@echo "  make docker-down - Stop Docker containers"
	@echo "  make migrate     - Run database migrations"

install:
	pip install -r requirements.txt

test:
	pytest

run:
	uvicorn main:app --reload

docker-up:
	docker-compose up -d
	@echo "Waiting for database..."
	@sleep 5
	docker-compose exec api alembic upgrade head

docker-down:
	docker-compose down

migrate:
	alembic upgrade head

