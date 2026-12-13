# DAY 13 - Generative AI and LLM Chatbot

## Project
AI Chatbot using Gemini API, Python, FastAPI and SQLite.

## Features
- Gemini LLM integration
- System prompt and conversation history
- Last 10 messages from Day 7 SQLite database
- Normal chat endpoint
- Streaming chat endpoint
- Rule-based fallback without API key
- HTML and JavaScript chat interface
- Error handling and empty response handling
- Temperature and maximum output tokens

## Installation
pip install -r requirements.txt

## API Key
Open .env and add your Gemini API key:
GEMINI_API_KEY=your_actual_api_key

Never upload .env to GitHub.

## Run
uvicorn main:app --reload

## Open chatbot
http://127.0.0.1:8000

## API documentation
http://127.0.0.1:8000/docs

## Endpoints
GET /
POST /chat
POST /chat/stream
GET /health

## Database
Reuses DAY-7/students.db and its messages table.
Messages are stored with sender and content columns.

## Responsible AI
- Do not share passwords or personal secrets.
- Verify important AI-generated information.
- The chatbot may make mistakes.
- Never treat generated answers as guaranteed facts.
