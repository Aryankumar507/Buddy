import os

os.environ.setdefault("LLM_MODEL", "openai:test-model")
os.environ.setdefault("BUDDY_API_TOKEN", "test-token")

import pytest
from fastapi.testclient import TestClient
from langchain.agents import create_agent
from langchain_core.language_models.fake_chat_models import FakeListChatModel

from app.api.deps import get_chat_service
from app.core.config import get_settings
from app.main import app
from app.services.chat_service import ChatService


@pytest.fixture
def client():
    # Fake model: tests need no API key and cost nothing
    agent = create_agent(model=FakeListChatModel(responses=["Hey there!"]), tools=[])
    app.dependency_overrides[get_chat_service] = lambda: ChatService(agent)
    yield TestClient(app)
    app.dependency_overrides.clear()


def auth() -> dict:
    return {"X-Buddy-Token": get_settings().buddy_api_token.get_secret_value()}


BODY = {"session_id": "s1", "message": "hi"}


def test_health(client):
    assert client.get("/api/v1/health").json() == {"status": "ok"}


def test_chat(client):
    response = client.post("/api/v1/chat", json=BODY, headers=auth())
    assert response.json() == {"session_id": "s1", "reply": "Hey there!"}


def test_wrong_token(client):
    response = client.post("/api/v1/chat", json=BODY, headers={"X-Buddy-Token": "no"})
    assert response.status_code == 401


def test_empty_message(client):
    body = {"session_id": "s1", "message": "   "}
    assert client.post("/api/v1/chat", json=body, headers=auth()).status_code == 422
