from pydantic import BaseModel

class ChatRequest(BaseModel):
    message: str

class PredictionRequest(BaseModel):
    attendance: float
    internal_mark: float
