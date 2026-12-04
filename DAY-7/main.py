from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
import logging

from database import engine, get_db
from models import Base, Student, Message
from schemas import (
    StudentCreate,
    StudentUpdate,
    StudentResponse,
    MessageCreate,
    MessageResponse
)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

Base.metadata.create_all(bind=engine)

app = FastAPI(title="DAY-7 Student CRUD API")


@app.get("/")
def home():
    return {"message": "Welcome to DAY-7 Student API"}


# CREATE STUDENT
@app.post("/students", response_model=StudentResponse, status_code=201)
def create_student(student: StudentCreate, db: Session = Depends(get_db)):
    new_student = Student(
        name=student.name,
        dept=student.dept
    )

    db.add(new_student)
    db.commit()
    db.refresh(new_student)

    logger.info("Student created: %s", new_student.id)
    return new_student


# GET ALL STUDENTS
@app.get("/students", response_model=list[StudentResponse])
def get_students(db: Session = Depends(get_db)):
    return db.query(Student).all()


# GET STUDENT BY ID
@app.get("/students/{student_id}", response_model=StudentResponse)
def get_student(student_id: int, db: Session = Depends(get_db)):
    student = db.query(Student).filter(
        Student.id == student_id
    ).first()

    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")

    return student


# UPDATE STUDENT
@app.put("/students/{student_id}", response_model=StudentResponse)
def update_student(
    student_id: int,
    updated_data: StudentUpdate,
    db: Session = Depends(get_db)
):
    student = db.query(Student).filter(
        Student.id == student_id
    ).first()

    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")

    student.name = updated_data.name
    student.dept = updated_data.dept

    db.commit()
    db.refresh(student)

    logger.info("Student updated: %s", student_id)
    return student


# DELETE STUDENT
@app.delete("/students/{student_id}")
def delete_student(student_id: int, db: Session = Depends(get_db)):
    student = db.query(Student).filter(
        Student.id == student_id
    ).first()

    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")

    db.delete(student)
    db.commit()

    logger.info("Student deleted: %s", student_id)
    return {"message": "Student deleted successfully"}


# STORE MESSAGE
@app.post("/messages", response_model=MessageResponse, status_code=201)
def create_message(message: MessageCreate, db: Session = Depends(get_db)):
    new_message = Message(
        sender=message.sender,
        content=message.content
    )

    db.add(new_message)
    db.commit()
    db.refresh(new_message)

    return new_message


# GET ALL MESSAGES
@app.get("/messages", response_model=list[MessageResponse])
def get_messages(db: Session = Depends(get_db)):
    return db.query(Message).all()
