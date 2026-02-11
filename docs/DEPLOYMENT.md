# Deployment Guide

## Prerequisites

- Docker and Docker Compose installed
- Kubernetes cluster (minikube, kind, or cloud provider)
- kubectl configured
- Python 3.9+ (for local development)

## Local Development

### 1. Setup Environment

```bash
# Clone repository
git clone <repository-url>
cd AISE

# Run setup script
./setup.sh

# Activate virtual environment
source venv/bin/activate
```

### 2. Train Model

```bash
python src/ml/train_model.py
```

### 3. Run Locally

```bash
# Using Python directly
uvicorn src.api.main:app --reload

# Or using Docker Compose
docker-compose up -d
```

### 4. Test API

```bash
# Health check
curl http://localhost:8000/health

# Detection endpoint
curl -X POST http://localhost:8000/detect \
  -H "Content-Type: application/json" \
  -d '{
    "packet_count": 1000,
    "byte_count": 100000,
    "duration": 10.0,
    "unique_src_ips": 10,
    "unique_dst_ips": 5,
    "unique_src_ports": 20,
    "unique_dst_ports": 5,
    "tcp_count": 800,
    "udp_count": 150,
    "icmp_count": 50,
    "syn_count": 400,
    "fin_count": 300,
    "rst_count": 100
  }'
```

## Docker Deployment

### Build Image

```bash
./scripts/build.sh
```

### Run Container

```bash
docker run -p 8000:8000 ddos-detection-api:latest
```

### Docker Compose

```bash
docker-compose up -d
docker-compose logs -f
```

## Kubernetes Deployment

### 1. Prepare Model

Ensure the trained model exists in `models/ddos_model.joblib`. The model will be mounted as a volume in Kubernetes.

### 2. Build and Push Image

```bash
# Build image
docker build -t ddos-detection-api:latest .

# Tag for registry (if using remote registry)
docker tag ddos-detection-api:latest <registry>/ddos-detection-api:latest
docker push <registry>/ddos-detection-api:latest
```

### 3. Update Deployment Image

Edit `k8s/deployment.yaml` to use your image:

```yaml
image: <registry>/ddos-detection-api:latest
```

### 4. Deploy

```bash
# Create namespace
kubectl apply -f k8s/namespace.yaml

# Create PVC (if using persistent storage)
kubectl apply -f k8s/pvc.yaml

# Deploy application
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml
kubectl apply -f k8s/hpa.yaml

# Or use kustomize
kubectl apply -k k8s/
```

### 5. Verify Deployment

```bash
# Check pods
kubectl get pods -n ddos-detection

# Check services
kubectl get services -n ddos-detection

# Check logs
kubectl logs -f deployment/ddos-detection-api -n ddos-detection

# Port forward for testing
kubectl port-forward service/ddos-detection-api-service 8000:80 -n ddos-detection
```

## CI/CD Deployment

The GitHub Actions workflow automatically deploys:

- **Staging**: On push to `develop` branch
- **Production**: On push to `main` branch

### Required Secrets

Configure these secrets in GitHub:

- `KUBECONFIG_STAGING`: Base64 encoded kubeconfig for staging
- `KUBECONFIG_PROD`: Base64 encoded kubeconfig for production
- `API_URL`: API endpoint URL for load testing

## Monitoring

### Prometheus Metrics

Metrics are available at `/metrics` endpoint:

- `ddos_detection_requests_total`: Total detection requests
- `ddos_detection_duration_seconds`: Request processing time
- `ddos_attacks_detected_total`: Total DDoS attacks detected

### Health Checks

- `/health`: Health check endpoint
- Kubernetes liveness and readiness probes configured

## Troubleshooting

### Model Not Loading

```bash
# Check if model file exists
kubectl exec -it <pod-name> -n ddos-detection -- ls -la /app/models/

# Check logs
kubectl logs <pod-name> -n ddos-detection
```

### Pod CrashLoopBackOff

```bash
# Check pod events
kubectl describe pod <pod-name> -n ddos-detection

# Check logs
kubectl logs <pod-name> -n ddos-detection --previous
```

### High Memory Usage

- Adjust resource limits in `k8s/deployment.yaml`
- Check HPA settings in `k8s/hpa.yaml`
