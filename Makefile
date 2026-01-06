# Enterprise AI Benchmarks - Makefile
# Usage: make [target]

.PHONY: setup lint test clean help all

# Default target
all: lint test

# Help
help:
	@echo "Available targets:"
	@echo "  setup  - Install dependencies"
	@echo "  lint   - Validate JSON syntax"
	@echo "  test   - Run all tests (schema validation, consistency checks)"
	@echo "  clean  - Remove generated files"
	@echo "  all    - Run lint and test (default)"

# Setup development environment
setup:
	@echo "Setting up development environment..."
	pip install --quiet jsonschema pytest
	@echo "Setup complete."

# Lint JSON files
lint:
	@echo "Linting JSON files..."
	@python3 scripts/lint.py

# Run tests
test:
	@echo "Running tests..."
	python3 -m pytest tests/ -v --tb=short
	@echo "All tests passed."

# Clean generated files
clean:
	@echo "Cleaning..."
	rm -rf __pycache__ .pytest_cache
	rm -rf tests/__pycache__ scripts/__pycache__
	find . -name "*.pyc" -delete
	find . -name ".DS_Store" -delete
	@echo "Clean complete."
