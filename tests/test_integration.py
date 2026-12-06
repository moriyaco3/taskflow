import os
import requests

BASE_URL = os.getenv(
    "BASE_URL",
    "http://localhost:8000"
)

def test_task_lifecycle():

    # 1. Create task
    response = requests.post(
        f"{BASE_URL}/tasks",
        json={
            "title": "Integration test task",
            "completed": False
        },
        timeout=5
    )

    assert response.status_code == 200

    task = response.json()

    assert "id" in task
    assert task["title"] == "Integration test task"
    assert task["completed"] is False

    task_id = task["id"]

    # 2. Read task
    response = requests.get(
        f"{BASE_URL}/tasks",
        timeout=5
    )

    assert response.status_code == 200
    assert task in response.json()

    # 3. Update task
    response = requests.put(
        f"{BASE_URL}/tasks/{task_id}",
        json={
            "title": "Updated task",
            "completed": True
        },
        timeout=5
    )

    assert response.status_code == 200

    updated_task = response.json()

    assert updated_task["id"] == task_id
    assert updated_task["title"] == "Updated task"
    assert updated_task["completed"] is True

    # 4. Verify update
    response = requests.get(
        f"{BASE_URL}/tasks",
        timeout=5
    )

    assert response.status_code == 200
    assert updated_task in response.json()

    # 5. Delete task
    response = requests.delete(
        f"{BASE_URL}/tasks/{task_id}",
        timeout=5
    )

    assert response.status_code == 200

    # 6. Verify deletion
    response = requests.get(
        f"{BASE_URL}/tasks",
        timeout=5
    )

    assert response.status_code == 200

    assert all(
        task["id"] != task_id
        for task in response.json()
    )