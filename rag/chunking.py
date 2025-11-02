# rag/chunking.py

import re
from typing import List

def clean_text(text: str) -> str:
    """
    Basic cleanup: remove extra spaces, normalize newlines.
    This makes chunking more predictable.
    """
    # Replace multiple newlines by a single newline
    text = re.sub(r"\n\s*\n+", "\n\n", text)
    # Strip spaces
    return text.strip()

def chunk_text(
    text: str,
    chunk_size: int = 800,
    chunk_overlap: int = 150,
) -> List[str]:
    """
    Split a long text into overlapping chunks.

    Why overlap?
    - suppose an important sentence is at the boundary between 2 chunks
    - without overlap, we might lose it
    - with overlap, both chunks contain part of the context

    We do a simple char-based chunking here to stay framework-free.
    """
    text = clean_text(text)

    if len(text) <= chunk_size:
        return [text]

    chunks = []
    start = 0
    text_len = len(text)

    while start < text_len:
        end = start + chunk_size
        chunk = text[start:end]

        # Avoid cutting in the middle of a word if possible
        if end < text_len:
            last_space = chunk.rfind(" ")
            if last_space != -1 and last_space > chunk_size * 0.5:
                chunk = chunk[:last_space]
                end = start + last_space

        chunks.append(chunk.strip())

        # move start, but keep some overlap
        start = end - chunk_overlap

    return chunks
