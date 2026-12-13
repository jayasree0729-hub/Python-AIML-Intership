from fastapi import APIRouter
from schemas import PredictionRequest
from services.ml import predict_marks

router = APIRouter()

@router.post("/predict")
def predict(data: PredictionRequest):
    result = predict_marks(data.attendance, data.internal_mark)
    return {"predicted_marks": result}
