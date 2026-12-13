import os
from dotenv import load_dotenv
from google import genai
from services.retriever import retrieve

load_dotenv()

def answer_question(question):
    context = retrieve(question)
    key = os.getenv("GEMINI_API_KEY")

    if not key or key == "your_api_key_here":
        return "Relevant information:\n" + context + "\n\nPlease configure your Gemini API key."

    try:
        client = genai.Client(api_key=key)
        prompt = f"""
        You are a helpful college student assistant.
        Answer using the context below.
        If the answer is not available, say so.
        Mention the source.

        Context:
        {context}

        Question:
        {question}
        """
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )
        return response.text
    except Exception as error:
        return f"Gemini API error: {str(error)}"

