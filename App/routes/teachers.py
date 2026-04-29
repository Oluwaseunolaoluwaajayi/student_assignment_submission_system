from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from App.database.deps import get_db
from App.models.teacher import Teacher

router = APIRouter()

@router.post("/teachers/")
def register_teacher(name: str, email: str, db: Session = Depends(get_db)):
    teacher = Teacher(name=name, email=email)

    db.add(teacher)
    db.commit()
    db.refresh(teacher)

    return teacher