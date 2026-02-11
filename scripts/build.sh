#!/bin/bash

set -e

IMAGE_NAME=${IMAGE_NAME:-ddos-detection-api}
VERSION=${VERSION:-latest}
REGISTRY=${REGISTRY:-ghcr.io}

echo "🔨 Building Docker image: $REGISTRY/$IMAGE_NAME:$VERSION"

# Build Docker image
docker build -t $IMAGE_NAME:$VERSION .

# Optionally tag for registry
if [ ! -z "$REGISTRY" ]; then
    docker tag $IMAGE_NAME:$VERSION $REGISTRY/$IMAGE_NAME:$VERSION
    echo "✅ Image tagged as $REGISTRY/$IMAGE_NAME:$VERSION"
fi

echo "✅ Build complete!"
