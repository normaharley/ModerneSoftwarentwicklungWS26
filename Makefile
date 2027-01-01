.PHONY: check fix test-ui

# Führt alle lokalen Qualitätsprüfungen aus
check:
	uv run ruff check .
	uv run ruff format --check .
	uv run mypy
	uv run lint-imports
	uv run pytest --cov-fail-under=100
	$(MAKE) test-ui

# Führt die automatisierten Oberflächentests aus
test-ui:
	PYTHONPATH=src:frontend uv run --locked pytest frontend/test_buergerstimme.py --no-cov -q

# Behebt Lint-Fehler automatisch und formatiert den Code
fix:
	uv run ruff check --fix .
	uv run ruff format .