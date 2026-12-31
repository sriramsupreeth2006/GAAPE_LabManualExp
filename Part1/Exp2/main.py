from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello World from FastAPI"}


from pydantic import BaseModel, ConfigDict

class Employee(BaseModel):
    model_config=ConfigDict(extra="ignore")
    #extra=ignore/allow/forbid
    age: int
    salary: float


@app.post("/predict")
def predict(emp: Employee):
    return {"prediction": "Approved"}