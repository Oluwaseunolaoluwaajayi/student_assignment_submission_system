from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from App.database.deps import get_db
from App.models.student import Student

router = APIRouter()

@router.post("/students/")
def register_student(name: str, email: str, db: Session = Depends(get_db)):
    student = Student(name=name, email=email)

    db.add(student)
    db.commit()
    db.refresh(student)

    return student