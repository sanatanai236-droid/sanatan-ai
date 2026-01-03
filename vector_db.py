import os
import pickle
import numpy as np
from typing import List, Dict, Any

class SimpleVectorDB:
    def __init__(self, path: str = "vector_store.pkl"):
        self.path = path
        self.chunks: List[str] = []
        self.metadatas: List[Dict[str, Any]] = []
        self.embeddings: np.ndarray = None
        self.load()

    def load(self):
        if os.path.exists(self.path):
            try:
                with open(self.path, 'rb') as f:
                    data = pickle.load(f)
                    self.chunks = data['chunks']
                    self.metadatas = data['metadatas']
                    self.embeddings = data['embeddings']
                print(f"Loaded {len(self.chunks)} chunks from {self.path}")
            except Exception as e:
                print(f"Failed to load DB: {e}. Starting fresh.")
                self.chunks = []
                self.metadatas = []
                self.embeddings = None
        else:
            print("No existing DB found. Starting fresh.")

    def save(self):
        with open(self.path, 'wb') as f:
            pickle.dump({
                'chunks': self.chunks,
                'metadatas': self.metadatas,
                'embeddings': self.embeddings
            }, f)
        print(f"Saved {len(self.chunks)} chunks to {self.path}")

    def add(self, texts: List[str], metadatas: List[Dict[str, Any]], embeddings: List[List[float]]):
        new_embeddings = np.array(embeddings, dtype=np.float32)
        
        self.chunks.extend(texts)
        self.metadatas.extend(metadatas)
        
        if self.embeddings is None:
            self.embeddings = new_embeddings
        else:
            self.embeddings = np.vstack([self.embeddings, new_embeddings])
        
        # Auto-save after add
        self.save()

    def query(self, query_embedding: List[float], k: int = 5):
        if self.embeddings is None or len(self.embeddings) == 0:
            return {'documents': [[]], 'metadatas': [[]]}

        query_vec = np.array(query_embedding, dtype=np.float32)
        
        # Normalize for cosine similarity
        norm_query = np.linalg.norm(query_vec)
        if norm_query > 0:
            query_vec = query_vec / norm_query
            
        # Compute cosine similarity
        # We assume database embeddings are NOT normalized, so we do it here?
        # Better to normalize everything. 
        # For speed let's just do dot product of normalized vectors.
        
        db_norms = np.linalg.norm(self.embeddings, axis=1)
        # Avoid div by zero
        db_norms[db_norms == 0] = 1e-10
        
        scores = np.dot(self.embeddings, query_vec) / db_norms
        
        # Get top k
        top_k_indices = np.argsort(scores)[::-1][:k]
        
        result_docs = [self.chunks[i] for i in top_k_indices]
        result_metas = [self.metadatas[i] for i in top_k_indices]
        
        return {
            'documents': [result_docs],
            'metadatas': [result_metas]
        }

    def count(self):
        return len(self.chunks)

    def get_existing_sources(self):
        sources = set()
        for m in self.metadatas:
            if 'source' in m:
                sources.add(m['source'])
        return sources
