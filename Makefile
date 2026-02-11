.PHONY: help setup test build deploy clean demo simulate

help:
	@echo "Available commands:"
	@echo "  make setup     - Setup development environment"
	@echo "  make test      - Run tests"
	@echo "  make build     - Build Docker image"
	@echo "  make deploy    - Deploy to Kubernetes"
	@echo "  make demo      - Run demo (API + traffic simulator)"
	@echo "  make simulate  - Run traffic simulator only"
	@echo "  make clean     - Clean temporary files"

setup:
	@./setup.sh

test:
	@pytest tests/ -v --cov=src --cov-report=term-missing

lint:
	@black --check src/ tests/
	@flake8 src/ tests/
	@mypy src/ --ignore-missing-imports || true

format:
	@black src/ tests/

build:
	@./scripts/build.sh

deploy:
	@./scripts/deploy.sh

demo:
	@./scripts/start_demo.sh

simulate:
	@export PYTHONPATH="${PYTHONPATH}:$(pwd)" && python scripts/simulate_traffic.py --mode demo --duration 60

clean:
	@find . -type d -name __pycache__ -exec rm -r {} +
	@find . -type f -name "*.pyc" -delete
	@find . -type f -name "*.pyo" -delete
	@find . -type d -name ".pytest_cache" -exec rm -r {} +
	@find . -type d -name ".mypy_cache" -exec rm -r {} +
	@rm -rf htmlcov/
	@rm -f .coverage coverage.xml
