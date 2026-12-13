from fastapi import APIRouter
from schemas import ChatRequest
from services.llm import answer_question
from db import save_chat, get_history

router = APIRouter()

@router.post("/chat")
def chat(data: ChatRequest):
    answer = answer_question(data.message)
    save_chat(data.message, answer)
    return {"question": data.message, "answer": answer, "source": "knowledge.txt"}

@router.get("/history")
def history():
    return {"history": get_history()}
