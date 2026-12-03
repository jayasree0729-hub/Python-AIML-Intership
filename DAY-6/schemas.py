from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    session_id: str = Field(..., min_length=1, max_length=100)
    message: str = Field(..., min_length=1, max_length=1000)


class ChatResponse(BaseModel):
    reply: str
    history: list[dict[str, str]]


class HistoryResponse(BaseModel):
    session_id: str
    history: list[dict[str, str]]


class StudentIn(BaseModel):
    id: int = Field(..., ge=1)
    name: str = Field(..., min_length=1, max_length=100)
    dept: str = Field(..., min_length=2, max_length=50)
    marks: float = Field(..., ge=0, le=100)
