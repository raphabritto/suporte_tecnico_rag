.PHONY: infra-up infra-down app-up app-down ingest seed test lint format typecheck all-checks

infra-up:
	docker compose -f compose.infra.yml up -d

infra-down:
	docker compose -f compose.infra.yml down

app-up:
	pip install -e . -q
	streamlit run app/ui/main.py

app-docker-up:
	docker compose -f compose.app.yml up -d

app-down:
	docker compose -f compose.app.yml down

seed:
	python -m app.ingestion.seed_data

ingest:
	python -m app.ingestion.run_ingestion

test:
	pytest tests/unit/ -v

test-cov:
	pytest tests/unit/ --cov=app --cov-report=term-missing

test-integration:
	INTEGRATION_TESTS=true pytest tests/integration/ -v

lint:
	ruff check app/ tests/

format:
	black app/ tests/
	ruff format app/ tests/

typecheck:
	mypy app/ --strict

all-checks: lint typecheck test
