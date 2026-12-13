import os
import sqlite3
import json
from pathlib import Path

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
from google import genai
from google.genai import types

BASE_DIR = Path(__file__).resolve().parent
ROOT_DIR = BASE_DIR.parent
DB_PATH = ROOT_DIR / "DAY-7" / "students.db"

load_dotenv(BASE_DIR / ".env")

API_KEY = os.getenv("GEMINI_API_KEY", "").strip()
MODEL_NAME = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")

client = genai.Client(api_key=API_KEY) if API_KEY else None

SYSTEM_PROMPT = """
You are a friendly and helpful AI chatbot.
Answer questions clearly using simple English.
Give step-by-step explanations when needed.
Do not invent facts or pretend to know information.
If you are unsure, clearly say that you are unsure.
Do not request passwords or sensitive personal information.
Keep answers useful and easy to understand.
"""

app = FastAPI(
    title="DAY 13 - Generative AI Chatbot",
    description="Gemini LLM chatbot with SQLite history and streaming",
    version="1.0"
)

app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")


class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=4000)


def get_connection():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(DB_PATH, timeout=10)
    connection.execute("""
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            sender TEXT,
            content TEXT
        )
    """)
    return connection


def save_message(sender, content):
    connection = get_connection()
    try:
        connection.execute(
            "INSERT INTO messages (sender, content) VALUES (?, ?)",
            (sender, content)
        )
        connection.commit()
    finally:
        connection.close()


def get_history(limit=10):
    connection = get_connection()
    try:
        rows = connection.execute(
            "SELECT sender, content FROM messages ORDER BY id DESC LIMIT ?",
            (limit,)
        ).fetchall()
    finally:
        connection.close()

    rows.reverse()
    return rows


def prepare_contents(history):
    contents = []

    for sender, content in history:
        role = "model" if sender in ("assistant", "model") else "user"

        contents.append(
            types.Content(
                role=role,
                parts=[types.Part.from_text(text=content)]
            )
        )

    return contents


def fallback_reply(message):
    text = message.lower()

    if any(word in text for word in ["hello", "hi", "hey"]):
        return "Hello! I am your AI chatbot. How can I help you today?"

    if "python" in text:
        return "Python is a programming language used in AI, machine learning, automation and web development."

    if "what is ai" in text or "artificial intelligence" in text:
        return "Artificial Intelligence is a technology that enables computers to perform tasks that normally require human intelligence."

    if "thank" in text:
        return "You are welcome! Feel free to ask another question."

    return (
        "I received your message: " + message +
        ". The Gemini API key is not configured yet, so I am using the rule-based fallback. "
        "Add your key to the .env file to enable AI-generated answers."
    )


def generate_answer(history):
    if not client:
        return fallback_reply(history[-1][1])

    try:
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prepare_contents(history),
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_PROMPT,
                temperature=0.7,
                max_output_tokens=1200
            )
        )

        answer = (response.text or "").strip()

        if not answer:
            return "The AI returned an empty response. Please try again."

        return answer

    except Exception as e:
        print('GEMINI ERROR:', type(e).__name__, str(e))
        return (
            "The AI service is temporarily unavailable. "
            "Please check your API key, network connection and API usage limits."
        )


@app.get("/")
def home():
    return FileResponse(BASE_DIR / "static" / "index.html")


@app.get("/health")
def health():
    return {
        "status": "running",
        "llm_enabled": client is not None,
        "database": str(DB_PATH),
        "model": MODEL_NAME
    }


@app.post("/chat")
def chat(request: ChatRequest):
    message = request.message.strip()

    if not message:
        raise HTTPException(status_code=400, detail="Message cannot be empty")

    save_message("user", message)

    history = get_history(10)
    answer = generate_answer(history)

    save_message("assistant", answer)

    return {
        "user_message": message,
        "assistant_reply": answer,
        "mode": "gemini" if client else "fallback"
    }


@app.post("/chat/stream")
def chat_stream(request: ChatRequest):
    message = request.message.strip()

    if not message:
        raise HTTPException(status_code=400, detail="Message cannot be empty")

    save_message("user", message)
    history = get_history(10)

    def generate():
        full_answer = ""

        if not client:
            full_answer = fallback_reply(message)
            yield full_answer
        else:
            try:
                for chunk in client.models.generate_content_stream(
                    model=MODEL_NAME,
                    contents=prepare_contents(history),
                    config=types.GenerateContentConfig(
                        system_instruction=SYSTEM_PROMPT,
                        temperature=0.7,
                        max_output_tokens=1200
                    )
                ):
                    piece = chunk.text or ""
                    if piece:
                        full_answer += piece
                        yield piece

                if not full_answer:
                    full_answer = "The AI returned an empty response. Please try again."
                    yield full_answer

            except Exception:
                full_answer = (
                    "The AI service is temporarily unavailable. "
                    "Please check your API key, network connection and usage limits."
                )
                yield full_answer

        save_message("assistant", full_answer)

    return StreamingResponse(
        generate(),
        media_type="text/plain",
        headers={"Cache-Control": "no-cache"}
    )


@app.get("/messages")
def messages():
    return {
        "messages": [
            {"sender": sender, "content": content}
            for sender, content in get_history(10)
        ]
    }


