from fastapi import APIRouter, UploadFile, File, Form, Depends, HTTPException
from sqlalchemy.orm import Session
from App.database.deps import get_db
from App.models.assignment import Assignment
from App.models.student import Student
import os
import uuid

router = APIRouter()

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@router.post("/assignments/")
def submit_assignment(
    student_id: int = Form(...),
    subject: str = Form(...),
    description: str = Form(...),
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    # ✅ Validate student
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    # ✅ Optional: file validation
    if not file.filename.endswith((".pdf", ".docx", ".txt")):
        raise HTTPException(status_code=400, detail="Invalid file type")

    # ✅ Unique filename
    unique_filename = f"{uuid.uuid4()}_{file.filename}"
    file_path = f"{UPLOAD_FOLDER}/{unique_filename}"

    # ✅ Save file safely
    try:
        with open(file_path, "wb") as f:
            f.write(file.file.read())
    except Exception:
        raise HTTPException(status_code=500, detail="File upload failed")

    # ✅ Save to DB
    assignment = Assignment(
        student_id=student_id,
        subject=subject,
        description=description,
        filename=unique_filename
    )

    db.add(assignment)
    db.commit()
    db.refresh(assignment)

    return {
        "id": assignment.id,
        "student_id": assignment.student_id,
        "subject": assignment.subject,
        "description": assignment.description,
        "filename": assignment.filename
    }