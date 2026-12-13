
from pathlib import Path
import os, re
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from dotenv import load_dotenv
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from google import genai

BASE = Path(__file__).resolve().parent
load_dotenv(BASE.parent / "DAY-13" / ".env")
API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")
client = genai.Client(api_key=API_KEY) if API_KEY else None

app = FastAPI(title="DAY 14 - RAG Document Q&A Chatbot")
app.mount("/static", StaticFiles(directory=BASE / "static"), name="static")

def load_documents():
    chunks = []
    for file in (BASE / "documents").glob("*.md"):
        content = file.read_text(encoding="utf-8")
        paragraphs = [p.strip() for p in content.split("\n") if p.strip()]
        words = " ".join(paragraphs).split()
        for start in range(0, len(words), 90):
            part = " ".join(words[start:start+110])
            if part:
                chunks.append({"text": part, "source": file.name})
    return chunks

chunks = load_documents()
texts = [item["text"] for item in chunks]
vectorizer = TfidfVectorizer(stop_words="english")
matrix = vectorizer.fit_transform(texts) if texts else None

class Question(BaseModel):
    question: str

@app.get("/")
def home():
    return FileResponse(BASE / "static" / "index.html")

@app.get("/health")
def health():
    return {"status": "running", "documents": len(list((BASE / "documents").glob("*.md"))), "chunks": len(chunks)}

@app.post("/chat")
def chat(data: Question):
    question = data.question.strip()
    if not question:
        return {"answer": "Please enter a question.", "sources": []}
    if matrix is None or client is None:
        return {"answer": "AI service is not configured. Check the Day 13 Gemini API key.", "sources": []}
    query_vector = vectorizer.transform([question])
    scores = cosine_similarity(query_vector, matrix).flatten()
    best = scores.argsort()[::-1][:3]
    matches = [chunks[i] for i in best if scores[i] >= 0.08]
    if not matches:
        return {"answer": "Not found in the available documents.", "sources": []}
    context = "\n\n".join(
        f"Source: {item['source']}\nContent: {item['text']}" for item in matches
    )
    prompt = f"""Answer the question using ONLY the document context below.
If the answer is not present in the context, reply exactly:
Not found in the available documents.
Do not use outside knowledge. Be clear and simple.

DOCUMENT CONTEXT:
{context}

QUESTION: {question}
ANSWER:"""
    try:
        response = client.models.generate_content(model=MODEL, contents=prompt)
        answer = response.text or "Not found in the available documents."
        return {"answer": answer, "sources": list(dict.fromkeys(x["source"] for x in matches))}
    except Exception as error:
        print("GEMINI ERROR:", error)
        return {"answer": "The AI service is temporarily unavailable. Please try again.", "sources": []}



