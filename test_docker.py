#!/usr/bin/env python3
import requests
import time

BASE_URL = "http://localhost:5000"

time.sleep(2)

# Test home
response = requests.get(f"{BASE_URL}/")
print("Home endpoint:", response.status_code)
print(response.json())
print()

# Test health
response = requests.get(f"{BASE_URL}/health")
print("Health endpoint:", response.status_code)
print(response.json())
print()

# Test get empty tasks
response = requests.get(f"{BASE_URL}/api/tasks")
print("Get tasks:", response.status_code)
print(response.json())
print()

# Test create task
response = requests.post(f"{BASE_URL}/api/tasks", 
                        json={"title": "Docker Task", "description": "Testing in Docker"})
print("Create task:", response.status_code)
print(response.json())
print()

# Test get all tasks
response = requests.get(f"{BASE_URL}/api/tasks")
print("Get tasks after creation:", response.status_code)
print(response.json())
print()

# Test get specific task
response = requests.get(f"{BASE_URL}/api/tasks/1")
print("Get task by ID:", response.status_code)
print(response.json())
print()

# Test update task
response = requests.put(f"{BASE_URL}/api/tasks/1",
                       json={"title": "Updated Docker Task", "completed": True})
print("Update task:", response.status_code)
print(response.json())
print()

# Test delete task
response = requests.delete(f"{BASE_URL}/api/tasks/1")
print("Delete task:", response.status_code)
print(response.json())
print()

# Verify task is deleted
response = requests.get(f"{BASE_URL}/api/tasks/1")
print("Get deleted task:", response.status_code)
print(response.json())
