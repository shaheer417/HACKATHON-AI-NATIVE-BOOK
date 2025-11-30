"""
Text Splitter Service
Splits documents into chunks for embedding and retrieval.
Pure Python implementation to avoid LangChain dependency.
"""

from typing import List
import re

class TextSplitterService:
    def __init__(self, chunk_size: int = 1000, chunk_overlap: int = 200):
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
        # Separators in order of preference
        self.separators = ["\n\n", "\n", ". ", " ", ""]

    def split_text(self, text: str) -> List[str]:
        """
        Split text into chunks recursively trying to keep chunks under chunk_size.
        """
        final_chunks = []
        if self._length_function(text) <= self.chunk_size:
            return [text]

        # Start with the largest separator
        self._split_text_recursive(text, self.separators, final_chunks)
        return final_chunks

    def _split_text_recursive(self, text: str, separators: List[str], final_chunks: List[str]):
        """
        Recursive helper to split text.
        """
        # If we run out of separators, just hard slice
        if not separators:
            for i in range(0, len(text), self.chunk_size - self.chunk_overlap):
                final_chunks.append(text[i:i + self.chunk_size])
            return

        separator = separators[0]
        next_separators = separators[1:]

        # If separator not found, go to next separator
        if separator and separator not in text:
            self._split_text_recursive(text, next_separators, final_chunks)
            return

        # Split by current separator
        splits = text.split(separator) if separator else list(text)
        
        current_chunk = []
        current_length = 0

        for split in splits:
            # Re-add separator length if it's not empty string
            sep_len = len(separator) if separator else 0
            split_len = self._length_function(split)
            
            # If a single split is too big, recurse on it
            if split_len > self.chunk_size:
                # First flush current chunk if exists
                if current_chunk:
                    self._add_chunk(current_chunk, separator, final_chunks)
                    current_chunk = []
                    current_length = 0
                # Recurse on the big split
                self._split_text_recursive(split, next_separators, final_chunks)
                continue

            # If adding this split exceeds chunk size, flush current chunk
            if current_length + split_len + sep_len > self.chunk_size:
                self._add_chunk(current_chunk, separator, final_chunks)
                current_chunk = []
                current_length = 0

            current_chunk.append(split)
            current_length += split_len + sep_len

        # Flush remaining
        if current_chunk:
            self._add_chunk(current_chunk, separator, final_chunks)

    def _add_chunk(self, splits: List[str], separator: str, final_chunks: List[str]):
        """Helper to join splits and add to final list."""
        text = separator.join(splits)
        if text.strip():
            final_chunks.append(text.strip())

    def _length_function(self, text: str) -> int:
        return len(text)

    def split_documents(self, documents: List[str]) -> List[str]:
        all_chunks = []
        for doc in documents:
            all_chunks.extend(self.split_text(doc))
        return all_chunks

# Create singleton instance
text_splitter_service = TextSplitterService()
