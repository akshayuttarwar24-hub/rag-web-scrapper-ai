import numpy as np
from rag.embedder import Embedder
from rag.vector_store import VectorStore
class QueryEngine:
    def __init__(self, embedder: Embedder, vector_store: VectorStore, chunks: list[str]):
        self.embedder = embedder
        self.vector_store = vector_store
        self.chunks = chunks

    def get_relevant_chunks(self, query: str, k: int = 5) -> list[str]:
        query_embedding = self.embedder.embed_query(query)
        if len(query_embedding.shape) == 1: 
            query_embedding = query_embedding.reshape(1, -1)
        distances, indices = self.vector_store.search_user_query(query_embedding, k)
        return [(self.chunks[idx], distances[0][i]) for i, idx in enumerate(indices[0])]