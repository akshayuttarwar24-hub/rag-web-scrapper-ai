import faiss 
import numpy as np
class VectorStore:

    def __init__(self, dimension: int = 768, hnsw_m: int = 32):
        self.index = faiss.IndexHNSWFlat(dimension, hnsw_m)

    def add_embeddings(self, embeddings: np.ndarray):
        self.index.add(embeddings)

    def search_user_query(self, query_embedding: np.ndarray, k: int = 4):
        if len(query_embedding.shape) == 1: 
            query_embedding = query_embedding.reshape(1, -1)
        return self.index.search(query_embedding, k)