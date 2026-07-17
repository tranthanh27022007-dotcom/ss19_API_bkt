from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship

from database import Base


class Classroom(Base):
    __tablename__ = "classrooms"

    id = Column(Integer, primary_key=True, index=True)
    class_code = Column(String(20), unique=True)
    class_name = Column(String(100))

    students = relationship(
        "Student",
        back_populates="classroom"
    )


class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    student_code = Column(String(20), unique=True)
    full_name = Column(String(100))
    email = Column(String(100))

    class_id = Column(
        Integer,
        ForeignKey("classrooms.id")
    )

    classroom = relationship(
        "Classroom",
        back_populates="students"
    )