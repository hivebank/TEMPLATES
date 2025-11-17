import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from main import app, Base, get_db

# Test database
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

@pytest.fixture(scope="function")
def test_db():
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)

@pytest.fixture
def client(test_db):
    return TestClient(app)

def test_root(client):
    response = client.get("/")
    assert response.status_code == 200
    assert "message" in response.json()

def test_register_user(client):
    response = client.post(
        "/auth/register",
        json={"email": "test@example.com", "username": "testuser", "password": "password123"}
    )
    assert response.status_code == 201
    assert response.json()["email"] == "test@example.com"
    assert response.json()["username"] == "testuser"

def test_register_duplicate_email(client):
    client.post(
        "/auth/register",
        json={"email": "test@example.com", "username": "testuser1", "password": "password123"}
    )
    response = client.post(
        "/auth/register",
        json={"email": "test@example.com", "username": "testuser2", "password": "password123"}
    )
    assert response.status_code == 400
    assert "Email already registered" in response.json()["detail"]

def test_login(client):
    client.post(
        "/auth/register",
        json={"email": "test@example.com", "username": "testuser", "password": "password123"}
    )
    response = client.post(
        "/auth/login",
        json={"username": "testuser", "password": "password123"}
    )
    assert response.status_code == 200
    assert "access_token" in response.json()
    assert response.json()["token_type"] == "bearer"

def test_login_invalid_credentials(client):
    response = client.post(
        "/auth/login",
        json={"username": "nonexistent", "password": "wrong"}
    )
    assert response.status_code == 401

def test_get_current_user(client):
    client.post(
        "/auth/register",
        json={"email": "test@example.com", "username": "testuser", "password": "password123"}
    )
    login_response = client.post(
        "/auth/login",
        json={"username": "testuser", "password": "password123"}
    )
    token = login_response.json()["access_token"]

    response = client.get(
        "/auth/me",
        headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == 200
    assert response.json()["username"] == "testuser"

def test_create_item(client):
    client.post(
        "/auth/register",
        json={"email": "test@example.com", "username": "testuser", "password": "password123"}
    )
    login_response = client.post(
        "/auth/login",
        json={"username": "testuser", "password": "password123"}
    )
    token = login_response.json()["access_token"]

    response = client.post(
        "/items",
        json={"title": "Test Item", "description": "Test Description"},
        headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == 201
    assert response.json()["title"] == "Test Item"

def test_list_items(client):
    client.post(
        "/auth/register",
        json={"email": "test@example.com", "username": "testuser", "password": "password123"}
    )
    login_response = client.post(
        "/auth/login",
        json={"username": "testuser", "password": "password123"}
    )
    token = login_response.json()["access_token"]

    client.post(
        "/items",
        json={"title": "Item 1", "description": "Description 1"},
        headers={"Authorization": f"Bearer {token}"}
    )
    client.post(
        "/items",
        json={"title": "Item 2", "description": "Description 2"},
        headers={"Authorization": f"Bearer {token}"}
    )

    response = client.get(
        "/items",
        headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == 200
    assert len(response.json()) == 2

def test_update_item(client):
    client.post(
        "/auth/register",
        json={"email": "test@example.com", "username": "testuser", "password": "password123"}
    )
    login_response = client.post(
        "/auth/login",
        json={"username": "testuser", "password": "password123"}
    )
    token = login_response.json()["access_token"]

    create_response = client.post(
        "/items",
        json={"title": "Original Title", "description": "Original Description"},
        headers={"Authorization": f"Bearer {token}"}
    )
    item_id = create_response.json()["id"]

    response = client.put(
        f"/items/{item_id}",
        json={"title": "Updated Title"},
        headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == 200
    assert response.json()["title"] == "Updated Title"

def test_delete_item(client):
    client.post(
        "/auth/register",
        json={"email": "test@example.com", "username": "testuser", "password": "password123"}
    )
    login_response = client.post(
        "/auth/login",
        json={"username": "testuser", "password": "password123"}
    )
    token = login_response.json()["access_token"]

    create_response = client.post(
        "/items",
        json={"title": "To Delete", "description": "Will be deleted"},
        headers={"Authorization": f"Bearer {token}"}
    )
    item_id = create_response.json()["id"]

    response = client.delete(
        f"/items/{item_id}",
        headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == 204
