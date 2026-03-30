from fastapi import FastAPI
from pydantic import BaseModel
from rag import retrieve, generate_answer

app = FastAPI()

class Query(BaseModel):
    query: str

@app.get("/")
def root():
    return {"status": "running"}

@app.post("/search")
def search(q: Query):
    chunks = retrieve(q.query)
    answer = generate_answer(q.query, chunks)

    return {
        "answer": answer,
        "sources": chunks
    }