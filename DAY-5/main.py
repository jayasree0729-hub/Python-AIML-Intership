from fastapi import FastAPI
from routers import chat, students

app = FastAPI(title="Day 5 FastAPI App")


@app.get("/")
def home():
    return {"message": "Hello World"}


@app.get("/health")
def health():
    return {"status": "ok"}


app.include_router(students.router)
app.include_router(chat.router)
