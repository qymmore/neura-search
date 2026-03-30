import faiss
import numpy as np
import requests
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

index = faiss.read_index("index.faiss")
chunks = np.load("chunks.npy", allow_pickle=True)

def embed_query(query):
    return model.encode([query])[0].astype("float32")

def retrieve(query, k=3):
    q_vec = embed_query(query)
    D, I = index.search(np.array([q_vec]), k)
    return [chunks[i] for i in I[0]]

def generate_answer(query, context_chunks):
    context = "\n".join(context_chunks)

    prompt = f"""
Answer the question using ONLY the context below.
Be concise and cite relevant parts.

Context:
{context}

Question:
{query}
"""

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "mistral",
            "prompt": prompt,
            "stream": False
        }
    )

    return response.json()["response"]