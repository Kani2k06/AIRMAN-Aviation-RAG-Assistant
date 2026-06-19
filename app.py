from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="AIRMAN Aviation RAG")

class QueryRequest(BaseModel):
    question: str
    debug: bool = False

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.post("/ask")
def ask_question(request: QueryRequest):
    return {
        "answer": "This is a placeholder response.",
        "citations": [],
        "retrieved_chunks": []
    }