import pytest
from unittest.mock import MagicMock, patch
from qdrant_client import QdrantClient
from backend.app.services.qdrant_client import get_qdrant_client

@pytest.fixture
def mock_qdrant_client():
    with patch('backend.app.services.qdrant_client.QdrantClient') as mock:
        yield mock.return_value

def test_get_qdrant_client(mock_qdrant_client):
    # Mock the settings to ensure API key and URL are passed correctly
    with patch('backend.app.services.qdrant_client.settings') as mock_settings:
        mock_settings.qdrant_url = "http://test-qdrant:6333"
        mock_settings.qdrant_api_key = "test_api_key"

        client = get_qdrant_client()

        # Assert that QdrantClient was initialized with the correct arguments
        mock_qdrant_client.assert_called_once_with(
            url="http://test-qdrant:6333",
            api_key="test_api_key",
        )
        assert isinstance(client, MagicMock) # Ensure our mock is returned
