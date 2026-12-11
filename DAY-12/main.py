from pathlib import Path
import joblib

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(
    title="DAY 12 - NLP Text Classifier",
    description="SMS Spam Classification using TF-IDF and Naive Bayes",
    version="1.0"
)

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "artifacts" / "spam_classifier.joblib"

model = joblib.load(MODEL_PATH) if MODEL_PATH.exists() else None

complaint_words = [
    "complaint",
    "not working",
    "does not work",
    "problem",
    "issue",
    "poor service",
    "refund",
    "broken",
    "worst",
    "very bad",
    "late delivery"
]


class TextRequest(BaseModel):
    text: str = Field(min_length=1, max_length=5000)


@app.get("/")
def home():
    return {
        "message": "Welcome to the NLP Text Classification API",
        "model": "TF-IDF + Naive Bayes",
        "endpoint": "/classify-text"
    }


@app.get("/health")
def health():
    return {
        "status": "running",
        "model_loaded": model is not None
    }


@app.post("/classify-text")
def classify_text(request: TextRequest):

    if model is None:
        raise HTTPException(
            status_code=503,
            detail="Model not found. Run python train_model.py first."
        )

    text = request.text.strip()

    if not text:
        raise HTTPException(status_code=400, detail="Text cannot be empty")

    prediction = model.predict([text])[0]

    probabilities = model.predict_proba([text])[0]
    classes = list(model.classes_)
    spam_probability = float(probabilities[classes.index("spam")])

    lower_text = text.lower()

    if prediction == "spam":
        message_tag = "spam"
    elif any(word in lower_text for word in complaint_words):
        message_tag = "complaint"
    else:
        message_tag = "normal"

    return {
        "input_text": text,
        "prediction": prediction,
        "message_tag": message_tag,
        "spam_probability": round(spam_probability, 4)
    }
