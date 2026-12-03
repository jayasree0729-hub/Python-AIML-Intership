import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import chat, students

app_title = os.getenv("APP_TITLE", "Day 6 FastAPI App")
allowed_origins_raw = os.getenv("ALLOWED_ORIGINS", "*")
allow_origins = [origin.strip() for origin in allowed_origins_raw.split(",") if origin.strip()]

app = FastAPI(title=app_title)

app.add_middleware(
    CORSMiddleware,
    allow_origins=allow_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def root():
    return {"message": "Day 6 FastAPI running"}


@app.get("/health")
def health():
    return {"status": "ok"}


app.include_router(students.router)
app.include_router(chat.router)
