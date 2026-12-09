from contextlib import asynccontextmanager
from typing import Annotated

import joblib
import pandas as pd

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

MODEL_BUNDLE = None

@asynccontextmanager
async def lifespan(app: FastAPI):
    global MODEL_BUNDLE
    MODEL_BUNDLE = joblib.load("models/best_model.joblib")
    print("ML model loaded successfully at startup!")
    yield
    MODEL_BUNDLE = None

app = FastAPI(
    title="Day 11 ML Prediction API",
    description="Breast Cancer Classification using a saved ML Pipeline",
    version="1.0.0",
    lifespan=lifespan
)

class PredictionInput(BaseModel):
    features: Annotated[
        list[float],
        Field(min_length=30, max_length=30)
    ]

@app.get("/")
def home():
    return {
        "message": "Day 11 ML API is running!",
        "model_version": "1.0.0"
    }

@app.get("/health")
def health():
    return {
        "status": "healthy",
        "model_loaded": MODEL_BUNDLE is not None
    }

@app.post("/predict")
def predict(input_data: PredictionInput):
    if MODEL_BUNDLE is None:
        raise HTTPException(status_code=503, detail="Model not loaded")

    features = input_data.features

    if not all(abs(value) < 1e10 for value in features):
        raise HTTPException(status_code=422, detail="Feature values are out of range")

    try:
        columns = MODEL_BUNDLE["feature_names"]
        input_df = pd.DataFrame([features], columns=columns)

        pipeline = MODEL_BUNDLE["pipeline"]
        prediction = int(pipeline.predict(input_df)[0])
        probabilities = pipeline.predict_proba(input_df)[0]
        confidence = float(probabilities[prediction])

        label = MODEL_BUNDLE["target_names"][prediction]

        return {
            "prediction": prediction,
            "result": label,
            "confidence": round(confidence, 4),
            "model_name": MODEL_BUNDLE["model_name"],
            "model_version": MODEL_BUNDLE["version"]
        }

    except Exception as error:
        raise HTTPException(status_code=400, detail=str(error))
