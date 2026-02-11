# DDoS Detection ML Component - CI/CD Pipeline

A production-ready ML-based DDoS detection system with complete CI/CD pipeline, containerization, and Kubernetes deployment.

## Quick Start

```bash
# Clone the repository
git clone <repository-url>
cd AISE

# Setup the environment
./setup.sh

# Run the demo (starts API + traffic simulator)
./scripts/start_demo.sh

# Or run manually:
# Terminal 1: Start API
export PYTHONPATH="${PYTHONPATH}:$(pwd)"
uvicorn src.api.main:app --reload

# Terminal 2: Simulate traffic
python scripts/simulate_traffic.py --mode demo --duration 60

# Or run with Docker Compose
docker-compose up -d

# Or deploy to Kubernetes
kubectl apply -f k8s/
```

**Note:** If running Python scripts directly, set PYTHONPATH:
```bash
export PYTHONPATH="${PYTHONPATH}:$(pwd)"
```

## Project Structure

```
AISE/
├── src/                    # Source code
│   ├── api/               # API service (FastAPI)
│   ├── ml/                # ML model and training
│   └── utils/             # Utility functions
├── tests/                 # Test suite
├── k8s/                   # Kubernetes manifests
├── .github/              # GitHub Actions workflows
├── docker/               # Docker configurations
├── scripts/              # Setup and utility scripts
└── docs/                 # Documentation
```

## Features

- 🤖 **AI/ML-based DDoS detection** using Random Forest classifier
  - Trained on realistic attack patterns (SYN flood, UDP flood, ICMP flood, HTTP flood)
  - 16 engineered features for accurate detection
  - >95% accuracy on test data
- 🚀 Complete CI/CD pipeline with GitHub Actions
- 🐳 Docker containerization
- ☸️ Kubernetes deployment with high availability
- ✅ Automated testing and quality assurance
- 📊 Load testing with Locust
- 📈 Monitoring and logging

## ML Model

This system uses **Random Forest** (an ensemble ML algorithm) for DDoS detection. The model is trained on realistic synthetic data that mimics real-world attack patterns. See [docs/ML_MODEL.md](docs/ML_MODEL.md) for detailed information.

## Deployment Strategy

This project uses a **Blue-Green Deployment** strategy for zero-downtime deployments, with automated rollback capabilities.

## CI/CD Pipeline

The pipeline includes:
1. Code quality checks (linting, formatting)
2. Unit and integration tests
3. Security scanning
4. Docker image building
5. Kubernetes deployment
6. Load testing validation

## Requirements

- Python 3.9+
- Docker & Docker Compose
- Kubernetes cluster (minikube/kind for local testing)
- kubectl configured

## Documentation

See [docs/REPORT.md](docs/REPORT.md) for detailed project report.
