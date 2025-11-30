import pytest
from backend.app.services.text_splitter import TextSplitterService

@pytest.fixture
def text_splitter_service():
    return TextSplitterService()

def test_split_text_basic(text_splitter_service):
    text = "This is a sentence. This is another sentence. And a third one."
    chunks = text_splitter_service.split_text(text)
    assert isinstance(chunks, list)
    assert len(chunks) > 0
    assert all(isinstance(chunk, str) for chunk in chunks)

def test_split_text_empty(text_splitter_service):
    text = ""
    chunks = text_splitter_service.split_text(text)
    assert chunks == []

def test_split_text_long_single_word(text_splitter_service):
    long_word = "a" * 1500  # Longer than chunk_size
    chunks = text_splitter_service.split_text(long_word)
    assert len(chunks) == 2  # Should split into two chunks
    assert len(chunks[0]) == 1000
    assert len(chunks[1]) == 700 # 1500 - 1000 + 200 overlap = 700

def test_split_documents(text_splitter_service):
    documents = [
        "Document 1, first sentence. Second sentence.",
        "Document 2, initial part. Continuing on. Ending now."
    ]
    chunks = text_splitter_service.split_documents(documents)
    assert isinstance(chunks, list)
    assert len(chunks) > 0
    assert all(isinstance(chunk, str) for chunk in chunks)
