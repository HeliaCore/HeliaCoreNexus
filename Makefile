.PHONY: dev build test lint docs clean

dev:
	uv sync --all-extras
	@echo "Dev environment ready. Run: heliacore demo"

build:
	uv build packages/core
	uv build packages/channels
	uv build packages/demo

test:
	uv run pytest --tb=short -q

lint:
	uv run ruff check packages/
	uv run ruff format --check packages/

format:
	uv run ruff format packages/

typecheck:
	uv run mypy packages/core/src/heliacore/ --ignore-missing-imports

build-frontend:
	cd frontend && npm ci && npm run build
	rm -rf packages/core/static/agentverse/*
	cp -r frontend/dist/* packages/core/static/agentverse/

docs:
	@echo "API docs at http://localhost:8080/docs"
	@echo "Use 'heliacore demo' to start and view"

clean:
	rm -rf dist/ build/ *.egg-info
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
