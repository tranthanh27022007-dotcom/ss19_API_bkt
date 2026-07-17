from fastapi import HTTPException
from sqlalchemy.orm import Session

from models import Student
from models import Classroom
from schemas import StudentCreate


def create_student_service(student: StudentCreate, db: Session):

    # Kiểm tra lớp học
    classroom = (
        db.query(Classroom)
        .filter(Classroom.id == student.class_id)
        .first()
    )

    if classroom is None:
        raise HTTPException(
            status_code=404,
            detail={
                "statusCode": 404,
                "message": "Không tìm thấy lớp học!",
                "data": None,
                "error": "ERR-CLASS-01",
                "path": "/students"
            }
        )

    # Kiểm tra trùng mã sinh viên
    existed = (
        db.query(Student)
        .filter(Student.student_code == student.student_code)
        .first()
    )

    if existed:
        raise HTTPException(
            status_code=400,
            detail={
                "statusCode": 400,
                "message": "Mã sinh viên đã tồn tại!",
                "data": None,
                "error": "ERR-STUDENT-01",
                "path": "/students"
            }
        )

    # Thêm sinh viên
    new_student = Student(
        student_code=student.student_code,
        full_name=student.full_name,
        email=student.email,
        class_id=student.class_id
    )

    db.add(new_student)
    db.commit()
    db.refresh(new_student)

    return {
        "statusCode": 201,
        "message": "Thêm mới sinh viên thành công!",
        "data": {
            "id": new_student.id,
            "student_code": new_student.student_code,
            "full_name": new_student.full_name,
            "email": new_student.email,
            "classroom": {
                "id": classroom.id,
                "class_code": classroom.class_code,
                "class_name": classroom.class_name
            }
        },
        "error": None,
        "path": "/students"
    }