import pytest
from unittest.mock import MagicMock, patch
from backend.app.services.embedding import EmbeddingService

@pytest.fixture
def mock_openai_client():
    with patch('backend.app.services.embedding.OpenAI') as mock:
        mock_instance = mock.return_value
        mock_instance.embeddings.create.return_value = MagicMock(
            data=[MagicMock(embedding=[0.1, 0.2, 0.3])]
        )
        yield mock_instance

@pytest.fixture
def embedding_service(mock_openai_client):
    # Ensure settings.openai_api_key is set for the service initialization
    with patch('backend.app.services.embedding.settings') as mock_settings:
        mock_settings.openai_api_key = "test_api_key"
        service = EmbeddingService()
        service.client = mock_openai_client # Inject the mocked client
        yield service

def test_generate_embedding(embedding_service, mock_openai_client):
    text = "test text"
    embedding = embedding_service.generate_embedding(text)

    mock_openai_client.embeddings.create.assert_called_once_with(
        model="text-embedding-3-small",
        input=text
    )
    assert embedding == [0.1, 0.2, 0.3]

def test_generate_embeddings_batch(embedding_service, mock_openai_client):
    texts = ["text1", "text2"]
    embeddings = embedding_service.generate_embeddings_batch(texts)

    mock_openai_client.embeddings.create.assert_called_once_with(
        model="text-embedding-3-small",
        input=texts
    )
    assert embeddings == [[0.1, 0.2, 0.3], [0.1, 0.2, 0.3]] # Mock returns same embedding for all