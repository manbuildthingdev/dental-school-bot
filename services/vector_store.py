from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

# Load model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Simple FAISS store
index = None
docs = []

def build_index(texts):
    global index, docs
    docs = texts
    embeddings = model.encode(texts)
    dim = embeddings.shape[1]
    index = faiss.IndexFlatL2(dim)
    index.add(np.array(embeddings, dtype="float32"))

def search(query, k=2):
    global index, docs
    if index is None:
        return ["Index not built yet."]
    q_emb = model.encode([query])
    D, I = index.search(np.array(q_emb, dtype="float32"), k)
    results = [docs[i] for i in I[0]]
    return results
