from fastapi import FastAPI
from pydantic import BaseModel
import requests

app = FastAPI(
    title="Local AI Study Coach",
    description="FastAPI + Ollama + Gemma"
)

class Question(BaseModel):
    question: str

@app.get("/")
def home():
    return {
        "message": "Local LLM API is running",
        "model": "gemma4:latest"
    }

@app.post("/ask")
def ask_llm(request: Question):
    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "gemma4:latest",
            "prompt": request.question,
            "stream": False
        }
    )
    result = response.json()
    print("\n========== LOCAL LLM ==========")
    print("Question:", request.question)
    print("Response:", result["response"])
    print("===============================\n")
    return {
        "question": request.question,
        "answer": result["response"]
    }