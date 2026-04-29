from fastapi import FastAPI
from App.database.db import Base, engine

# IMPORTANT: register models
from App.models import student, teacher, assignment, comment

from App.routes.students import router as student_router
from App.routes.teachers import router as teacher_router
from App.routes.assignments import router as assignment_router

app = FastAPI(
    title="STUDENT ASSIGNMENT SUBMISSION SYSTEM",
    description="A system for students to submit assignments and teachers to review them",
    version="1.0.0"
)

Base.metadata.create_all(bind=engine)

app.include_router(student_router)
app.include_router(teacher_router)
app.include_router(assignment_router)

@app.get("/")
def home():
    return {"message": "Student Assignment API running"}