import pytest
from fastapi.testclient import TestClient

from main import app
from database import engine
from models import Base


@pytest.fixture
def client():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)

    with TestClient(app) as test_client:
        yield test_client


def test_create_student(client):
    response = client.post(
        "/students",
        json={"name": "Arun", "dept": "AIML"}
    )

    assert response.status_code == 201
    assert response.json()["name"] == "Arun"


def test_get_all_students(client):
    client.post(
        "/students",
        json={"name": "Priya", "dept": "CSE"}
    )

    response = client.get("/students")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_get_student_by_id(client):
    created = client.post(
        "/students",
        json={"name": "Kumar", "dept": "AIML"}
    )

    student_id = created.json()["id"]
    response = client.get(f"/students/{student_id}")

    assert response.status_code == 200
    assert response.json()["name"] == "Kumar"


def test_update_student(client):
    created = client.post(
        "/students",
        json={"name": "Arun", "dept": "CSE"}
    )

    student_id = created.json()["id"]

    response = client.put(
        f"/students/{student_id}",
        json={"name": "Arun Kumar", "dept": "AIML"}
    )

    assert response.status_code == 200
    assert response.json()["name"] == "Arun Kumar"


def test_delete_student(client):
    created = client.post(
        "/students",
        json={"name": "Priya", "dept": "CSE"}
    )

    student_id = created.json()["id"]
    response = client.delete(f"/students/{student_id}")

    assert response.status_code == 200
    assert response.json()["message"] == "Student deleted successfully"


def test_student_not_found(client):
    response = client.get("/students/999")

    assert response.status_code == 404


def test_validation_error(client):
    response = client.post(
        "/students",
        json={"name": "A", "dept": "AIML"}
    )

    assert response.status_code == 422


def test_create_and_get_message(client):
    response = client.post(
        "/messages",
        json={"sender": "Arun", "content": "Hello"}
    )

    assert response.status_code == 201

    messages = client.get("/messages")

    assert messages.status_code == 200
    assert messages.json()[0]["content"] == "Hello"
