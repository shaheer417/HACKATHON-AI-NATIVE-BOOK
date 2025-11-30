import pytest
from httpx import AsyncClient
from backend.app.main import app
from unittest.mock import patch, MagicMock
import os

@pytest.fixture(scope="module")
def anyio_backend():
    return "asyncio"

@pytest.fixture
def mock_indexing_service():
    with patch('backend.app.services.indexing.indexing_service') as mock_service:
        mock_service.index_markdown_docs.return_value = (3, 10)  # Example return values
        yield mock_service

@pytest.mark.asyncio
async def test_index_content_success(mock_indexing_service):
    async with AsyncClient(app=app, base_url="http://test") as client:
        response = await client.post("/api/index")

    assert response.status_code == 200
    assert response.json() == {"status": "Indexing complete", "files_indexed": 3, "vectors_added": 10}
    mock_indexing_service.index_markdown_docs.assert_called_once()

@pytest.mark.asyncio
async def test_index_content_failure(mock_indexing_service):
    mock_indexing_service.index_markdown_docs.side_effect = Exception("Test indexing failure")

    async with AsyncClient(app=app, base_url="http://test") as client:
        response = await client.post("/api/index")

    assert response.status_code == 500
    assert "Indexing failed" in response.json()["detail"]
    mock_indexing_service.index_markdown_docs.assert_called_once()