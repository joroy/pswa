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
	pip install -r requirements.txt

install-dev: install
	pip install -r requirements-dev.txt

lint:
	ruff check .

format:
	ruff format .

test:
	pytest

build:
	uv build

clean:
	rm -rf build dist .pytest_cache .ruff_cache
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete