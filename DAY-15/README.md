# Student AI Assistant

A FastAPI application combining a RAG chatbot and student marks prediction.

## Setup

1. Open the DAY-15 folder.
2. Create a virtual environment: `python -m venv venv`
3. Activate it: `.\venv\Scripts\Activate.ps1`
4. Install packages: `pip install -r requirements.txt`
5. Copy `.env.example` to `.env` and add your Gemini API key.
6. Run: `uvicorn main:app --reload`

## Endpoints

- `/health` – application status
- `/chat` – ask questions
- `/predict` – predict student marks
- `/history` – view chat history

## Technologies

Python, FastAPI, RAG, Gemini, Scikit-learn, SQLite.
