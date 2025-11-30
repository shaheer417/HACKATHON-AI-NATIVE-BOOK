import os
import glob
import uuid
from typing import Tuple
from qdrant_client.http.models import Distance, VectorParams
from app.core.config import settings
from app.services.qdrant_client import get_qdrant_client
from app.services.embedding import embedding_service
from app.services.text_splitter import text_splitter_service

QDRANT_COLLECTION_NAME = "ai_book_content"

class IndexingService:
    def __init__(self):
        self.qdrant_client = get_qdrant_client()
        self.embedding_service = embedding_service
        self.text_splitter_service = text_splitter_service
        self._ensure_collection()

    def _ensure_collection(self):
        try:
            collections = self.qdrant_client.get_collections().collections
            if QDRANT_COLLECTION_NAME not in [c.name for c in collections]:
                self.qdrant_client.recreate_collection(
                    collection_name=QDRANT_COLLECTION_NAME,
                    vectors_config=VectorParams(size=1536, distance=Distance.COSINE),
                )
        except Exception as e:
            print(f"Error ensuring collection: {e}")

    async def index_markdown_docs(self) -> Tuple[int, int]:
        # Robustly find frontend/docs relative to this file
        current_dir = os.path.dirname(os.path.abspath(__file__))
        project_root = os.path.abspath(os.path.join(current_dir, "../../../"))
        docs_path = os.path.join(project_root, "frontend/docs")
        
        markdown_files = glob.glob(os.path.join(docs_path, "**/*.md"), recursive=True)

        files_indexed = 0
        vectors_added = 0

        for file_path in markdown_files:
            try:
                with open(file_path, "r", encoding="utf-8") as f:
                    content = f.read()

                chunks = self.text_splitter_service.split_text(content)
                if not chunks:  # Skip empty files or files that result in no chunks
                    continue

                # Generate embeddings for all chunks in a batch
                embeddings = self.embedding_service.generate_embeddings_batch(chunks)

                # Prepare points for upserting
                points = []
                for i, chunk in enumerate(chunks):
                    # Extract header from the first line of the chunk, or use filename
                    header = chunk.split('\n')[0].strip('# ') or os.path.basename(file_path)
                    points.append({
                        "id": uuid.uuid4().hex,  # Unique ID for each chunk
                        "vector": embeddings[i],
                        "payload": {"text": chunk, "source": file_path, "header": header, "chunk_id": i}
                    })

                # Upsert points to Qdrant in batches
                response = self.qdrant_client.upsert(
                    collection_name=QDRANT_COLLECTION_NAME,
                    wait=True,
                    points=points
                )
                print(f"Indexed {len(chunks)} chunks from {file_path}. Qdrant response: {response}")
                files_indexed += 1
                vectors_added += len(chunks)

            except Exception as e:
                print(f"Error indexing file {file_path}: {e}")
                continue

        return files_indexed, vectors_added

indexing_service = IndexingService()