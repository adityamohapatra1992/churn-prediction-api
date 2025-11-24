import joblib
import pandas as pd

# Load pipeline
pipe = joblib.load("churn_pipeline.joblib")

# Sample input (same format API will receive)
sample = {
    "CreditScore": 600,
    "Geography": "France",
    "Gender": "Male",
    "Age": 40,
    "Tenure": 3,
    "Balance": 60000,
    "NumOfProducts": 2,
    "HasCrCard": 1,
    "IsActiveMember": 1,
    "EstimatedSalary": 50000
}

df = pd.DataFrame([sample])

# Run prediction
prob = pipe.predict_proba(df)[0][1]
pred = int(prob >= 0.35)  # using your custom threshold

print("Probability:", prob)
print("Prediction:", pred)
