from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import pandas as pd

# initialize FastAPI app
app = FastAPI(title="FraudShield API", version="1.0")

# loading trained model
# we load this GLOBAL variable so we don't reload the file for every request.
print("⏳ Loading Model...")
model = joblib.load("fraud_model.pkl")
print("✅ Model Loaded!")

# defining input data format
class Transaction(BaseModel):
    amount: float
    avg_spend: float  # In real life, we would fetch this from the Feature Store (Redis)
    # We don't need user_id or transaction_id for the model

# prediction endpoint
@app.post("/predict")
def predict_fraud(data: Transaction):
    # Convert incoming JSON to a DataFrame : what XGBoost expects
    df = pd.DataFrame([[data.amount, data.avg_spend]], columns=["amount", "avg_spend"])
   
    # The model returns [0] for safe or [1] for fraud
    prediction = model.predict(df)[0]
    probability = model.predict_proba(df)[0][1]
    
    result = "FRAUD" if prediction == 1 else "SAFE"
    
    return {
        "status": "success",
        "prediction": result,
        "fraud_probability": float(probability),
        "alert": bool(prediction == 1)
    }