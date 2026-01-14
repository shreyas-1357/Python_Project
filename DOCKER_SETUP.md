# Docker Setup Guide for Flask DevOps App

## Prerequisites
- Docker Desktop installed and running
- Current working directory: `C:\Users\SWAROOP\Desktop\flask-devops-app`

---

## Step-by-Step Docker Commands

### Step 1: Build the Docker Image
```bash
docker build -t flask-devops-app:v1.0 .
```
**What it does:**
- Builds Docker image from the Dockerfile
- Tags it as `flask-devops-app:v1.0`
- Uses local `python:3.10` image (must be available)
- Installs dependencies from `requirements.txt`
- Copies `app.py` to the container

**Expected output:**
```
[+] Building ... FINISHED
=> [1/5] FROM docker.io/library/python:3.10
=> [2/5] WORKDIR /app
=> [3/5] COPY requirements.txt .
=> [4/5] RUN pip install --no-cache-dir -r requirements.txt
=> [5/5] COPY app.py .
```

---

### Step 2: Run the Docker Container
```bash
docker run -d -p 5000:5000 --name flask-app flask-devops-app:v1.0
```
**What it does:**
- `-d` = Run in detached mode (background)
- `-p 5000:5000` = Map port 5000 from container to host
- `--name flask-app` = Give container a friendly name
- Starts the Gunicorn server on port 5000

**Expected output:**
```
55df87d5902e12ddc0617f1bff8cc5d5f868e9d0052c1a4409e4da1907fea340
```
(Container ID will be different)

---

### Step 3: Verify Container is Running
```bash
docker ps
```
**Expected output:**
```
CONTAINER ID   IMAGE                   COMMAND                  STATUS              PORTS
55df87d5902e   flask-devops-app:v1.0   "gunicorn --bind 0.0…"  Up 23 seconds       0.0.0.0:5000->5000/tcp   flask-app
```

---

### Step 4: Check Container Logs
```bash
docker logs flask-app
```
**Expected output:**
```
[2026-01-14 17:40:42 +0000] [1] [INFO] Starting gunicorn 21.2.0
[2026-01-14 17:40:42 +0000] [1] [INFO] Listening at: http://0.0.0.0:5000 (1)
[2026-01-14 17:40:42 +0000] [1] [INFO] Using worker: sync
[2026-01-14 17:40:42 +0000] [7] [INFO] Booting worker with pid: 7
```

---

## Step 5: Test the API Endpoints

### Option A: Using Docker Exec with curl

#### Test Home Endpoint
```bash
docker exec flask-app curl -s http://localhost:5000/
```
**Expected response:**
```json
{"hostname":"55df87d5902e","message":"Welcome to Flask DevOps API","timestamp":"2026-01-14T17:38:40.410821","version":"1.0.0"}
```

#### Test Health Endpoint
```bash
docker exec flask-app curl -s http://localhost:5000/health
```
**Expected response:**
```json
{"status":"healthy","timestamp":"2026-01-14T17:38:46.487675"}
```

#### Test Get Tasks
```bash
docker exec flask-app curl -s http://localhost:5000/api/tasks
```
**Expected response:**
```json
{"count":0,"tasks":[]}
```

---

### Option B: Using Python Test Script

Create `test_docker.py` and run:
```bash
python test_docker.py
```

---

## Container Management Commands

### Stop the Container
```bash
docker stop flask-app
```

### Start the Container Again
```bash
docker start flask-app
```

### Remove the Container (if stopped)
```bash
docker rm flask-app
```

### View Container Logs (last 20 lines)
```bash
docker logs flask-app --tail 20
```

### View Real-time Container Logs
```bash
docker logs -f flask-app
```

---

## Image Management Commands

### List All Images
```bash
docker images
```

### Remove the Image
```bash
docker rmi flask-devops-app:v1.0
```

### Tag Image with New Version
```bash
docker tag flask-devops-app:v1.0 flask-devops-app:v2.0
```

---

## Full Workflow (Start to Finish)

```bash
# 1. Build image
docker build -t flask-devops-app:v1.0 .

# 2. Run container
docker run -d -p 5000:5000 --name flask-app flask-devops-app:v1.0

# 3. Check if running
docker ps

# 4. View logs
docker logs flask-app

# 5. Test endpoints
docker exec flask-app curl -s http://localhost:5000/health

# 6. When done, stop container
docker stop flask-app

# 7. Remove container
docker rm flask-app
```

---

## Cleanup (Remove Everything)

```bash
# Stop container
docker stop flask-app

# Remove container
docker rm flask-app

# Remove image
docker rmi flask-devops-app:v1.0
```

---

## Troubleshooting

### Container won't start
```bash
docker logs flask-app
```

### Port 5000 already in use
```bash
docker run -d -p 5001:5000 --name flask-app flask-devops-app:v1.0
# Access at http://localhost:5001
```

### Remove all containers and images
```bash
docker system prune -a
```

---

## Docker Compose Alternative

Instead of manual commands, use Docker Compose:
```bash
docker-compose up --build -d
```

To stop:
```bash
docker-compose down
```

