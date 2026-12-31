from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()

# Input Validation using Field
class Employee(BaseModel):
    age: int = Field(gt=0, lt=100)
    salary: float = Field(gt=0)

class PredictionResponse(BaseModel):
    prediction: str
    probability: float

@app.get("/")
def home():
    return {"message": "Hello World from FastAPI"}

@app.post("/predict", response_model=PredictionResponse)
def predict(data: Employee):
    return {
        "prediction": "Approved",
        "probability": 0.92
    }   
