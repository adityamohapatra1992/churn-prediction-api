from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import pandas as pd

# Load model once at startup
pipe = joblib.load("churn_pipeline.joblib")

# Request schema
class CustomerInput(BaseModel):
    CreditScore: float
    Geography: str
    Gender: str
    Age: float
    Tenure: float
    Balance: float
    NumOfProducts: float
    HasCrCard: int
    IsActiveMember: int
    EstimatedSalary: float

app = FastAPI()

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/predict")
def predict_customer(data: CustomerInput):
    df = pd.DataFrame([data.dict()])

    prob = pipe.predict_proba(df)[0][1]
    prob = float(prob)  # Convert numpy float → Python float

    prediction = int(prob >= 0.35)  # Convert numpy bool → Python int

    return {
        "prediction": prediction,
        "probability": prob
    }

