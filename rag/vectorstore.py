# rag/vectorstore.py

from typing import List, Dict, Any, Optional
import os
import chromadb
from chromadb.config import Settings

class VectorStore:
    """
    Thin wrapper over Chroma to:
    - create/get a collection
    - add documents (with embeddings)
    - search by query embedding
    """

    def __init__(
        self,
        persist_directory: str = "./chroma_db",
        collection_name: str = "docs",
    ):
        os.makedirs(persist_directory, exist_ok=True)

        self.client = chromadb.PersistentClient(
            path=persist_directory,
            settings=Settings(allow_reset=True)
        )

        self.collection = self.client.get_or_create_collection(
            name=collection_name,
            metadata={"hnsw:space": "cosine"},
        )

    def add_texts(
        self,
        texts: List[str],
        embeddings: List[List[float]],
        metadatas: Optional[List[Dict[str, Any]]] = None,
        ids: Optional[List[str]] = None,
    ):
        """
        Add a batch of texts + their embeddings to the collection.
        """
        if ids is None:
            ids = [f"doc-{i}" for i in range(len(texts))]

        if metadatas is None:
            # at least set empty metadata
            metadatas = [{} for _ in range(len(texts))]

        self.collection.add(
            ids=ids,
            documents=texts,
            embeddings=embeddings,
            metadatas=metadatas,
        )

    def similarity_search(
        self,
        query_embedding: List[float],
        k: int = 5,
    ):
        """
        Given an embedding, return the top-k most similar documents.
        """
        res = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=k,
        )
        # Chroma returns dicts of lists, we'll normalize
        documents = res["documents"][0]
        metadatas = res["metadatas"][0]
        ids = res["ids"][0]
        distances = res["distances"][0] if "distances" in res else None

        return [
            {
                "id": _id,
                "document": doc,
                "metadata": meta,
                "distance": dist if distances else None,
            }
            for _id, doc, meta, dist in zip(ids, documents, metadatas, distances or [None]*len(documents))
        ]

    def reset(self):
        """
        Danger: remove all documents in the collection.
        Useful during development.
        """
        self.client.reset()
