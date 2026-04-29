from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from App.database.db import Base

class Comment(Base):
    __tablename__ = "comments"

    id = Column(Integer, primary_key=True, index=True)
    comment = Column(String)

    teacher_id = Column(Integer, ForeignKey("teachers.id"))
    assignment_id = Column(Integer, ForeignKey("assignments.id"))

    teacher = relationship("Teacher", back_populates="comments")
    assignment = relationship("Assignment", back_populates="comments")