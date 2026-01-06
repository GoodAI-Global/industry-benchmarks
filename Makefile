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
	@python3 -c '\
import json; \
from pathlib import Path; \
errors = []; \
for f in Path(".").rglob("*.json"): \
    try: \
        json.loads(f.read_text()); \
    except json.JSONDecodeError as e: \
        errors.append(f"{f}: {e}"); \
        print(f"FAIL: {f}"); \
if errors: \
    exit(1); \
else: \
    print("All JSON files are valid."); \
'

# Run tests
test:
	@echo "Running tests..."
	python3 -m pytest tests/ -v --tb=short
	@echo "All tests passed."

# Clean generated files
clean:
	@echo "Cleaning..."
	rm -rf __pycache__ .pytest_cache
	rm -rf tests/__pycache__
	find . -name "*.pyc" -delete
	find . -name ".DS_Store" -delete
	@echo "Clean complete."
