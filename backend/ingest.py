import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

def load_docs():
    with open("data/docs.txt", "r") as f:
        return f.read().split("\n")

docs = load_docs()
embeddings = model.encode(docs)

dim = embeddings.shape[1]
index = faiss.IndexFlatL2(dim)
index.add(np.array(embeddings).astype("float32"))

faiss.write_index(index, "index.faiss")

with open("chunks.npy", "wb") as f:
    np.save(f, np.array(docs))

print("Local index built.")