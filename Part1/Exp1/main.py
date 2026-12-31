from fastapi import FastAPI
app = FastAPI()
@app.get("/predict")
def predict(age: int, salary: float):
    return {"age": age, "salary": salary}