from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from routers.chat import router as chat_router
from routers.prediction import router as prediction_router
from db import init_db

app = FastAPI(title="Student AI Assistant")

@app.on_event("startup")
def startup():
    init_db()

app.mount("/static", StaticFiles(directory="static"), name="static")
app.include_router(chat_router)
app.include_router(prediction_router)

@app.get("/")
def home():
    from fastapi.responses import FileResponse
    return FileResponse("static/index.html")

@app.get("/health")
def health():
    return {"status": "healthy", "project": "Student AI Assistant"}
