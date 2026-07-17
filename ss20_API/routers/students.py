from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session

from database import get_db
from schemas import StudentCreate
from services import (
    get_all_students_service,
    create_student_service
)

router = APIRouter(
    prefix="/students",
    tags=["Students"]
)


@router.get("")
def get_students(db: Session = Depends(get_db)):
    return get_all_students_service(db)


@router.post("", status_code=201)
def create_student(
    student: StudentCreate,
    db: Session = Depends(get_db)
):
    return create_student_service(student, db)