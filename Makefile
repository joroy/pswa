.PHONY: help install lint format test build clean

PYTHON := python3
PACKAGE := pswa

help:
	@echo "Targets:"
	@echo "  install  Install dependencies"
	@echo "  lint     Run linter"
	@echo "  format   Format code"
	@echo "  test     Run tests"
	@echo "  build    Build wheel and sdist"
	@echo "  clean    Remove generated files"

install:
	uv sync

lint:
	uv run ruff check .

lint-fix:
	uv run ruff check --fix .

lint-format:
	uv run ruff format .

lint-all: lint-fix lint-format

test:
	uv run pytest

start:
	uv run streamlit run streamlit_app.py

build:
	uv build

clean:
	rm -rf build dist .pytest_cache .ruff_cache
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete