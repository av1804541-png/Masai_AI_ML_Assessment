
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Dict, Any
import math

from src.predict import predict_one, feature_columns
from src.agent import CareAgent
from src.rag import retrieve_policy

app = FastAPI(
    title="Customer Support AI API",
    description="Refund risk prediction and customer support API",
    version="1.0.0"
)

agent = CareAgent()

class PredictionRequest(BaseModel):
    order: Dict[str, Any]

class MessageRequest(BaseModel):
    message: str = Field(..., min_length=1)

class TriageRequest(BaseModel): 
    message: str = Field(..., min_length=1)

@app.get("/health")
def health():
    return {"status": "healthy", "message": "API is running"}

@app.post("/predict-risk")
def predict_risk(request: PredictionRequest):
    missing = [col for col in feature_columns if col not in request.order]
    if missing:
        raise HTTPException(
            status_code=422,
            detail={"error": "Missing required features", "missing": missing}
        )

    invalid = []
    for col in feature_columns:
        try:
            value = float(request.order[col])
            if not math.isfinite(value):
                invalid.append(col)
        except (TypeError, ValueError):
            invalid.append(col)

    if invalid:
        raise HTTPException(
            status_code=422,
            detail={"error": "Features must be finite numeric values", "invalid": invalid}
        )

    try:
        return predict_one(request.order)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/triage")
def triage(request: TriageRequest):
    try:
        return {"triage_result": agent.run(request.message)}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/ask")
def ask(request: MessageRequest):
    try:
        return {
            "question": request.message,
            "policy_results": retrieve_policy(request.message, top_k=3)
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
