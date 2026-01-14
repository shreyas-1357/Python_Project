Write-Host "Building and running Flask app..."

# Build
docker build -t flask-devops-app:latest .

# Stop old container if exists
docker stop flask-app 2>$null
docker rm flask-app 2>$null

# Run new container
docker run -d `
  --name flask-app `
  -p 5000:5000 `
  flask-devops-app:latest

Write-Host "Container running on http://localhost:5000"
Write-Host "Test with: curl http://localhost:5000/health"