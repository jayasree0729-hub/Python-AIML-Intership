# Day 14 - RAG Document Q&A Chatbot

## Features
- Loads five Markdown documents.
- Splits documents into smaller chunks.
- Uses TF-IDF keyword retrieval to find the top three matching chunks.
- Sends retrieved context to Gemini.
- Displays source filenames.
- Returns Not found when no document matches.

## Run
Install requirements using `pip install -r requirements.txt`.
Run `uvicorn main:app --reload`.
Open http://127.0.0.1:8000.

The app reuses the Gemini API key from `../DAY-13/.env`.
