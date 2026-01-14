# Flask DevOps Application

A simple Flask REST API for demonstrating DevOps practices with AWS, Docker, Kubernetes, and Jenkins.

## Features

- RESTful API endpoints
- Health check endpoint
- Simple task management
- Containerized with Docker
- CI/CD with Jenkins
- Deployed on AWS EKS

## Local Development

### Prerequisites

- Python 3.8+
- pip

### Setup

1. Clone the repository
2. Create virtual environment:
```bash
   python3 -m venv venv
   source venv/bin/activate
```
3. Install dependencies:
```bash
   pip install -r requirements.txt
```
4. Run the application:
```bash
   python app.py
```
5. Access at `http://localhost:5000`

### Testing

Run tests with pytest:
```bash
pytest tests/ -v
```

## API Endpoints

- `GET /` - Home page with API info
- `GET /health` - Health check
- `GET /api/tasks` - Get all tasks
- `POST /api/tasks` - Create a new task
- `GET /api/tasks/<id>` - Get specific task

## Example Usage
```bash
# Create a task
curl -X POST http://localhost:5000/api/tasks \
  -H "Content-Type: application/json" \
  -d '{"title": "My Task", "description": "Task description"}'

# Get all tasks
curl http://localhost:5000/api/tasks
```

## License

MIT 