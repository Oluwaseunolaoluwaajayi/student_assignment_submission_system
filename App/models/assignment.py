# from pydantic import BaseModel, EmailStr 

# class Assignment(BaseModel):
#     title: str
#     student_name: str
#     subject: str
#     description: str
#     file_name: str
#     comments: list[str] = [] 


from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from App.database.db import Base

class Assignment(Base):
    __tablename__ = "assignments"

    id = Column(Integer, primary_key=True, index=True)
    subject = Column(String)
    description = Column(String)
    filename = Column(String)

    student_id = Column(Integer, ForeignKey("students.id"))

    student = relationship("Student", back_populates="assignments")
    comments = relationship("Comment", back_populates="assignment")