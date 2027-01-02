import os
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from google import genai
from google.genai import types

load_dotenv()

app = FastAPI(title="Gemini LLM Experiment")

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = os.getenv("GEMINI_MODEL")

if not API_KEY:
    raise RuntimeError("GEMINI_API_KEY is missing")

# Initialize Gemini client
client = genai.Client(api_key=API_KEY)

# Define input structure
class PromptRequest(BaseModel):
    prompt: str
    temperature: float = 0.7
    max_tokens: int = 500

@app.get("/")
def home():
    return {
        "message": "Gemini API with FastAPI is running"
    }

@app.post("/generate")
def generate_response(request: PromptRequest):
    try:
        response = client.models.generate_content(
            model=MODEL,
            contents=request.prompt,
            config=types.GenerateContentConfig(
                temperature=request.temperature,
                max_output_tokens=request.max_tokens,
                system_instruction=(
                    "You are a helpful AI assistant. "
                    "Provide clear and accurate answers."
                )
            )
        )

        return {
            "model": MODEL,
            "prompt": request.prompt,
            "response": response.text
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Gemini API error: {str(e)}"
        )