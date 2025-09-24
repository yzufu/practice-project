import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.database import Base, engine, SessionLocal

client = TestClient(app)

@pytest.fixture(scope="function")
def test_db():
    # Создание тестовой БД
    Base.metadata.create_all(bind=engine)
    yield
    # Очистка после тестов
    Base.metadata.drop_all(bind=engine)

def test_root_endpoint():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["status"] == "running"

def test_create_note(test_db):
    note_data = {"title": "Test Note", "content": "Test content"}
    response = client.post("/api/v1/notes/", json=note_data)
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == note_data["title"]
    assert data["content"] == note_data["content"]
    assert "id" in data

def test_get_notes(test_db):
    # Сначала создаем заметку
    note_data = {"title": "Test Note", "content": "Test content"}
    client.post("/api/v1/notes/", json=note_data)
    
    response = client.get("/api/v1/notes/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
    assert data[0]["title"] == note_data["title"]

def test_logs_analyze():
    response = client.get("/api/v1/logs/analyze")
    assert response.status_code == 200
    data = response.json()
    assert "analysis" in data
    assert "suspicious_activity" in data