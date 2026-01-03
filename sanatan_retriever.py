import numpy as np
from vector_db import SimpleVectorDB
from sentence_transformers import SentenceTransformer

# MUST be 768-dim to match vector_store.pkl
EMBED_MODEL = "all-mpnet-base-v2"

embedder = SentenceTransformer(EMBED_MODEL)

db = SimpleVectorDB(path="vector_store.pkl")

def retrieve_scriptures(query: str, k: int = 5):
    query_embedding = embedder.encode(query, normalize_embeddings=True).tolist()
    results = db.query(query_embedding, k=k)

    docs = results["documents"][0]
    metas = results["metadatas"][0]

    out = []
    for d, m in zip(docs, metas):
        out.append({
            "text": d,
            "source": m.get("source", "Unknown"),
            "chapter": m.get("chapter", ""),
            "verse": m.get("verse", "")
        })
    return out
