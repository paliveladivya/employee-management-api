
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from main import app
from database.connection import Base, get_db
import models.employee


# Separate temporary database for testing
engine = create_engine(
    "sqlite://",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool
)

TestingSessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


@pytest.fixture
def client():
    Base.metadata.create_all(bind=engine)

    def override_get_db():
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.clear()
    Base.metadata.drop_all(bind=engine)


def test_create_employee(client):
    response = client.post(
        "/employees/",
        json={
            "name": "Rahul",
            "email": "rahul@example.com",
            "department": "IT",
            "salary": 45000
        }
    )

    assert response.status_code == 201
    assert response.json()["name"] == "Rahul"


def test_get_employees(client):
    client.post(
        "/employees/",
        json={
            "name": "Priya",
            "email": "priya@example.com",
            "department": "HR",
            "salary": 40000
        }
    )

    response = client.get("/employees/")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_update_employee(client):
    created = client.post(
        "/employees/",
        json={
            "name": "Rahul",
            "email": "rahul@example.com",
            "department": "IT",
            "salary": 45000
        }
    )

    employee_id = created.json()["id"]

    response = client.put(
        f"/employees/{employee_id}",
        json={"department": "Finance"}
    )

    assert response.status_code == 200
    assert response.json()["department"] == "Finance"


def test_search_employee(client):
    client.post(
        "/employees/",
        json={
            "name": "Divya",
            "email": "divya@example.com",
            "department": "AI",
            "salary": 50000
        }
    )

    response = client.get(
        "/employees/search?department=AI"
    )

    assert response.status_code == 200
    assert response.json()[0]["name"] == "Divya"


def test_delete_employee(client):
    created = client.post(
        "/employees/",
        json={
            "name": "Rahul",
            "email": "rahul@example.com",
            "department": "IT",
            "salary": 45000
        }
    )

    employee_id = created.json()["id"]

    response = client.delete(
        f"/employees/{employee_id}"
    )

    assert response.status_code == 200


def test_employee_not_found(client):
    response = client.get("/employees/999")

    assert response.status_code == 404
