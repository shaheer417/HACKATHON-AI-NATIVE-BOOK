import pytest
from httpx import AsyncClient
from backend.app.main import app
from unittest.mock import patch, MagicMock
from sqlalchemy.orm import Session
from backend.app.models.chat_history import ChatHistory
import uuid

@pytest.fixture(scope="module")
def anyio_backend():
    return "asyncio"

@pytest.fixture
def mock_rag_pipeline():
    with patch('backend.app.api.endpoints.rag_pipeline') as mock_pipeline:
        mock_pipeline.answer_question.return_value = {
            "response": "Mocked AI response",
            "sources": []
        }
        yield mock_pipeline

@pytest.fixture
def mock_db_session():
    db_mock = MagicMock(spec=Session)
    db_mock.query.return_value.filter.return_value.order_by.return_value.all.return_value = []
    yield db_mock

@pytest.mark.asyncio
async def test_chat_new_session_success(mock_rag_pipeline, mock_db_session):
    async with AsyncClient(app=app, base_url="http://test") as client:
        response = await client.post("/api/chat", params={
            "query": "Hello AI"
        }, dependencies={'db': mock_db_session})

    assert response.status_code == 200
    json_response = response.json()
    assert json_response["answer"] == "Mocked AI response"
    assert "session_id" in json_response
    assert mock_rag_pipeline.answer_question.called
    assert mock_db_session.add.call_count == 2
    assert mock_db_session.commit.call_count == 2

@pytest.mark.asyncio
async def test_chat_with_session_id_and_context(mock_rag_pipeline, mock_db_session):
    session_id = str(uuid.uuid4())
    mock_db_session.query.return_value.filter.return_value.order_by.return_value.all.return_value = [
        ChatHistory(session_id=session_id, user_query="user1", bot_response="bot1"),
        ChatHistory(session_id=session_id, user_query="user2", bot_response="bot2"),
    ]

    async with AsyncClient(app=app, base_url="http://test") as client:
        response = await client.post("/api/chat", params={
            "query": "Explain context",
            "session_id": session_id,
            "context_text": "This is important context."
        }, dependencies={'db': mock_db_session})

    assert response.status_code == 200
    json_response = response.json()
    assert json_response["answer"] == "Mocked AI response"
    assert json_response["session_id"] == session_id
    mock_rag_pipeline.answer_question.assert_called_once()
    called_query = mock_rag_pipeline.answer_question.call_args[0][0]
    assert "Context: This is important context.\n\nQuery: Explain context" in called_query
    assert mock_db_session.add.call_count == 2
    assert mock_db_session.commit.call_count == 2

@pytest.mark.asyncio
async def test_chat_failure(mock_rag_pipeline, mock_db_session):
    mock_rag_pipeline.answer_question.side_effect = Exception("RAG pipeline error")

    async with AsyncClient(app=app, base_url="http://test") as client:
        response = await client.post("/api/chat", params={
            "query": "Fail me"
        }, dependencies={'db': mock_db_session})

    assert response.status_code == 500
    assert "Chat failed" in response.json()["detail"]
    mock_rag_pipeline.answer_question.assert_called_once()