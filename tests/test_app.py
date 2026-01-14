import pytest
import json
from app import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    # Clear tasks before each test
    from app import tasks
    tasks.clear()
    with app.test_client() as client:
        yield client

def test_home(client):
    """Test the home endpoint"""
    response = client.get('/')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert 'message' in data
    assert data['version'] == '1.0.0'

def test_health(client):
    """Test the health check endpoint"""
    response = client.get('/health')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data['status'] == 'healthy'

def test_get_empty_tasks(client):
    """Test getting tasks when none exist"""
    response = client.get('/api/tasks')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data['count'] == 0

def test_create_task(client):
    """Test creating a new task"""
    response = client.post('/api/tasks',
                          data=json.dumps({'title': 'Test Task', 'description': 'Test Description'}),
                          content_type='application/json')
    assert response.status_code == 201
    data = json.loads(response.data)
    assert data['title'] == 'Test Task'
    assert data['completed'] == False

def test_create_task_missing_title(client):
    """Test creating task without title"""
    response = client.post('/api/tasks',
                          data=json.dumps({'description': 'No title'}),
                          content_type='application/json')
    assert response.status_code == 400

def test_get_task_by_id(client):
    """Test getting a specific task by ID"""
    # Create a task first
    client.post('/api/tasks',
                data=json.dumps({'title': 'Task 1'}),
                content_type='application/json')
    
    # Get the task
    response = client.get('/api/tasks/1')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data['id'] == 1
    assert data['title'] == 'Task 1'

def test_get_nonexistent_task(client):
    """Test getting a task that doesn't exist"""
    response = client.get('/api/tasks/999')
    assert response.status_code == 404

def test_update_task(client):
    """Test updating a task"""
    # Create a task first
    client.post('/api/tasks',
                data=json.dumps({'title': 'Original Title'}),
                content_type='application/json')
    
    # Update the task
    response = client.put('/api/tasks/1',
                         data=json.dumps({'title': 'Updated Title', 'completed': True}),
                         content_type='application/json')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data['title'] == 'Updated Title'
    assert data['completed'] == True

def test_delete_task(client):
    """Test deleting a task"""
    # Create a task first
    client.post('/api/tasks',
                data=json.dumps({'title': 'Task to Delete'}),
                content_type='application/json')
    
    # Delete the task
    response = client.delete('/api/tasks/1')
    assert response.status_code == 200
    
    # Verify it's deleted
    response = client.get('/api/tasks/1')
    assert response.status_code == 404