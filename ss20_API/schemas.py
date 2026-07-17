from pydantic import BaseModel, EmailStr, Field


class StudentCreate(BaseModel):
    student_code: str = Field(
        min_length=3,
        max_length=20
    )

    full_name: str = Field(
        min_length=2,
        max_length=100
    )

    email: EmailStr

    class_id: int = Field(
        ge=1
    )