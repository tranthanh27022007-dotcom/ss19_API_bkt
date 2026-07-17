from sqlalchemy.orm import Session
from sqlalchemy.orm import joinedload

from models import Student
from models import Classroom


def get_all_students_service(db: Session):

    students = (
        db.query(Student)
        .options(joinedload(Student.classroom))
        .all()
    )

    data = []

    for student in students:
        data.append(
            {
                "id": student.id,
                "student_code": student.student_code,
                "full_name": student.full_name,
                "email": student.email,
                "classroom": {
                    "id": student.classroom.id,
                    "class_code": student.classroom.class_code,
                    "class_name": student.classroom.class_name,
                },
            }
        )

    return {
        "statusCode": 200,
        "message": "Lấy danh sách sinh viên thành công!",
        "data": data,
        "error": None,
        "path": "/students",
    }