import csv
from pathlib import Path
from fastapi import APIRouter, HTTPException, status
from schemas import StudentIn

router = APIRouter(prefix="/students", tags=["Students"])

CSV_PATH = Path(__file__).resolve().parents[2] / "Day 4" / "clean.csv"


def load_students() -> list[dict]:
    if not CSV_PATH.exists():
        return []
    with CSV_PATH.open(mode="r", encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


@router.get("")
def get_students(dept: str | None = None):
    students = load_students()
    if dept is None:
        return students
    return [
        s for s in students
        if s.get("dept", "").strip().lower() == dept.strip().lower()
    ]


@router.get("/{student_id}")
def get_student(student_id: int):
    students = load_students()
    for student in students:
        try:
            if int(student.get("id", -1)) == student_id:
                return student
        except ValueError:
            continue
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Student not found",
    )


@router.post("", status_code=status.HTTP_201_CREATED)
def create_student(student: StudentIn):
    return {"message": "Student validated successfully", "student": student}
