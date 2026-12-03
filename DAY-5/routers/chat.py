from fastapi import APIRouter
from schemas import ChatRequest, ChatResponse

router = APIRouter(tags=["Chat"])


def rule_based_reply(user_message: str) -> str:
    msg = user_message.strip().lower()
    if msg in {"hi", "hello", "hey"}:
        return "Hello! How can I help you today?"
    elif "help" in msg:
        return "Ask me anything!"
    return f"You said: {user_message}"


@router.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    reply = rule_based_reply(request.message)
    return ChatResponse(reply=reply)
