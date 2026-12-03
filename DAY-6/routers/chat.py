from fastapi import APIRouter, Depends, HTTPException, status
from schemas import ChatRequest, ChatResponse, HistoryResponse

router = APIRouter(tags=["Chat & History"])

# In-memory session store: session_id -> list of messages
session_store: dict[str, list[dict[str, str]]] = {}


def get_session_store() -> dict[str, list[dict[str, str]]]:
    return session_store


def generate_reply(message: str) -> str:
    msg = message.strip().lower()
    if msg in {"hi", "hello", "hey"}:
        return "Hello! How can I help you today?"
    if "help" in msg:
        return "You can chat with /chat or check /history/{session_id}."
    return f"You said: {message}"


@router.post("/chat", response_model=ChatResponse, status_code=status.HTTP_200_OK)
async def chat_endpoint(
    payload: ChatRequest,
    store: dict[str, list[dict[str, str]]] = Depends(get_session_store),
):
    if not payload.message.strip():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Message cannot be blank spaces",
        )

    history = store.setdefault(payload.session_id, [])
    history.append({"role": "user", "content": payload.message})

    reply = generate_reply(payload.message)
    history.append({"role": "assistant", "content": reply})

    return ChatResponse(reply=reply, history=history)


@router.get("/history/{session_id}", response_model=HistoryResponse)
async def get_history(
    session_id: str,
    store: dict[str, list[dict[str, str]]] = Depends(get_session_store),
):
    if session_id not in store:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Session not found",
        )
    return HistoryResponse(session_id=session_id, history=store[session_id])


@router.delete("/history/{session_id}", status_code=status.HTTP_200_OK)
async def delete_history(
    session_id: str,
    store: dict[str, list[dict[str, str]]] = Depends(get_session_store),
):
    if session_id not in store:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Session not found",
        )
    del store[session_id]
    return {"message": f"History deleted for session '{session_id}'"}
