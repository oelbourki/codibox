.PHONY: help install install-dev test lint format type-check clean build publish bump-version

help: ## Show this help message
	@echo "Available commands:"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-20s\033[0m %s\n", $$1, $$2}'

install: ## Install package in production mode
	pip install -e .

install-dev: ## Install package with dev dependencies
	pip install -e ".[dev]"
	pip install pre-commit
	pre-commit install

test: ## Run tests
	python test/test_both_backends.py

lint: ## Run linting checks with ruff
	ruff check .

format: ## Format code with ruff
	ruff format .

format-check: ## Check code formatting without making changes
	ruff format --check .

type-check: ## Run type checking with mypy
	python -m mypy . --ignore-missing-imports --explicit-package-bases

check: format-check lint type-check ## Run all checks (format, lint, type)

pre-push: format lint format-check ## Run checks before pushing (format, lint, verify)
	@echo "✅ All pre-push checks passed! Ready to push."

clean: ## Clean build artifacts
	rm -rf build/
	rm -rf dist/
	rm -rf *.egg-info
	rm -rf .eggs
	find . -type d -name __pycache__ -exec rm -r {} +
	find . -type f -name "*.pyc" -delete
	find . -type f -name "*.pyo" -delete
	find . -type f -name "*.pyd" -delete
	find . -type d -name "*.egg-info" -exec rm -r {} +
	find . -type d -name ".pytest_cache" -exec rm -r {} +
	find . -type d -name ".mypy_cache" -exec rm -r {} +

build: clean ## Build package
	python -m build

publish-test: build ## Publish to TestPyPI
	twine upload --repository testpypi dist/*

publish: build ## Publish to PyPI (requires credentials)
	twine upload dist/*

bump-patch: ## Bump patch version (1.1.0 -> 1.1.1)
	python scripts/bump_version.py patch

bump-minor: ## Bump minor version (1.1.0 -> 1.2.0)
	python scripts/bump_version.py minor

bump-major: ## Bump major version (1.1.0 -> 2.0.0)
	python scripts/bump_version.py major

version: ## Show current version
	@python -c "import re; content = open('pyproject.toml').read(); print(re.search(r'version\\s*=\\s*[\"\\']([^\"\\']+)[\"\\']', content).group(1))"

# ci: install-dev check test ## Run CI checks locally
