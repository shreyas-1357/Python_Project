#!/bin/bash

echo "Building and running Flask app..."

# Build
docker build -t flask-devops-app:latest .

# Stop old container if exists
docker stop flask-app 2>/dev/null || true
docker rm flask-app 2>/dev/null || true

# Run new container
docker run -d \
  --name flask-app \
  -p 5000:5000 \
  flask-devops-app:latest

echo "Container running on http://localhost:5000"
echo "Test with: curl http://localhost:5000/health"