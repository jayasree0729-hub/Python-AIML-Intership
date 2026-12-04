# DAY-7: Databases with FastAPI and API Testing

## Technologies
- Python
- FastAPI
- SQLite
- SQLAlchemy
- Pytest
- TestClient

## Installation
pip install -r requirements.txt

## Run API
uvicorn main:app --reload

## API Documentation
http://127.0.0.1:8000/docs

## Run Tests
python -m pytest -v

## Student Endpoints
POST /students
GET /students
GET /students/{student_id}
PUT /students/{student_id}
DELETE /students/{student_id}

## Message Endpoints
POST /messages
GET /messages
