from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Query(BaseModel):
    question: str


@app.get("/")
def root():
    return {"message": "Carnatic RAPTOR RAG API"}