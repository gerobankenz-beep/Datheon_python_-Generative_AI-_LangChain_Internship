from pydantic import BaseModel, Field, EmailStr

class Student(BaseModel):
    
    student_name: str = Field(min_length=3)

    reg_number: str = Field(min_length=1)

    age: int = Field(gt=15)

    course: str = Field(min_length=3)

    email: EmailStr

