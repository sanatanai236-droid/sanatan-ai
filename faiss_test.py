import faiss

index = faiss.read_index("sanatan_data")
print("FAISS index loaded")
print("Total vectors:", index.ntotal)
