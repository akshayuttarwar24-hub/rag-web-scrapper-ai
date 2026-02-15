from sentence_transformers import SentenceTransformer
import numpy as np

class Embedder:
    def __init__(self, model_name = "sentence-transformers/all-MiniLM-L6-v2"):
        self.model = SentenceTransformer(model_name)

    def embed_documents(self, texts: list[str]) -> np.ndarray:
        return self.model.encode(texts)

    def embed_query(self, query: str) -> np.ndarray:
        return np.array(self.model.encode(query).astype('float32'))