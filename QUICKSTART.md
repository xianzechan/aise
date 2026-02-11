# Quick Start Guide

Get up and running in 5 minutes!

## Prerequisites

- Python 3.9+
- Docker (optional, for containerized deployment)
- Git

## Step 1: Clone and Setup

```bash
git clone <your-repository-url>
cd AISE
./setup.sh
```

This will:
- Create a virtual environment
- Install all dependencies
- Train the ML model
- Run initial tests

## Step 2: Run Locally

### Option A: Python Directly

```bash
source venv/bin/activate
uvicorn src.api.main:app --reload
```

### Option B: Docker Compose

```bash
docker-compose up -d
```

The API will be available at `http://localhost:8000`

## Step 3: Test the API

```bash
# Using the test script
./scripts/test_api.sh

# Or manually
curl http://localhost:8000/health
```

## Step 4: Deploy to Kubernetes (Optional)

```bash
# Build Docker image
./scripts/build.sh

# Deploy
./scripts/deploy.sh staging
```

## Next Steps

- Read [DEPLOYMENT.md](docs/DEPLOYMENT.md) for detailed deployment instructions
- Check [REPORT.md](docs/REPORT.md) for the complete project report
- Review [CONTRIBUTING.md](CONTRIBUTING.md) for development guidelines

## Troubleshooting

### Model not found error
Run: `python src/ml/train_model.py`

### Port already in use
Change the port: `uvicorn src.api.main:app --port 8001`

### Docker build fails
Ensure Docker is running: `docker ps`
