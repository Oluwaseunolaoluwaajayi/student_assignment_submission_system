# from pydantic import BaseModel, EmailStr



# class Teacher(BaseModel):
#     name: str
#     email: EmailStr


from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from App.database.db import Base

class Teacher(Base):
    __tablename__ = "teachers"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)

    comments = relationship("Comment", back_populates="teacher")

