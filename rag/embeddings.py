# rag/embeddings.py

from sentence_transformers import SentenceTransformer
from typing import List

class Embeddings:
    """
    Simple wrapper around sentence-transformers to:
    - load the model once
    - expose a clean .embed() method
    """
    def __init__(self, model_name: str = "sentence-transformers/all-MiniLM-L6-v2"):
        # this downloads / loads the model
        self.model = SentenceTransformer(model_name)

    def embed(self, texts: List[str]) -> List[List[float]]:
        """
        Encode a list of texts into vectors.
        Returns a list of lists (plain Python) so it's easy to store.
        """
        # sentence-transformers returns numpy array
        embs = self.model.encode(
            texts,
            batch_size=32,
            show_progress_bar=False,
            convert_to_numpy=True,
        )
        return embs.tolist()
