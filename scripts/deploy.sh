#!/bin/bash

set -e

ENVIRONMENT=${1:-staging}
NAMESPACE="ddos-detection"

if [ "$ENVIRONMENT" = "production" ]; then
    NAMESPACE="ddos-detection"
elif [ "$ENVIRONMENT" = "staging" ]; then
    NAMESPACE="ddos-detection-staging"
else
    echo "Usage: $0 [staging|production]"
    exit 1
fi

echo "🚀 Deploying to $ENVIRONMENT environment..."

# Check if kubectl is available
if ! command -v kubectl &> /dev/null; then
    echo "❌ kubectl is not installed"
    exit 1
fi

# Apply Kubernetes manifests
echo "📦 Applying Kubernetes manifests..."
kubectl apply -f k8s/ --namespace=$NAMESPACE

# Wait for deployment to be ready
echo "⏳ Waiting for deployment to be ready..."
kubectl rollout status deployment/ddos-detection-api --namespace=$NAMESPACE --timeout=5m

# Get service information
echo "✅ Deployment complete!"
echo ""
echo "Service information:"
kubectl get services --namespace=$NAMESPACE
echo ""
echo "Pod status:"
kubectl get pods --namespace=$NAMESPACE
