# from pydantic import BaseModel, EmailStr

# class Student(BaseModel):
#     name: str
#     email: EmailStr


from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from App.database.db import Base

class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)

    assignments = relationship("Assignment", back_populates="student")

