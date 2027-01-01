from pydantic import BaseModel, EmailStr, Field

class StudentRegi(BaseModel):
    name: str = Field(min_length=3, max_length=30)
    email: EmailStr
    age: int = Field(gt=10)

data = {
    "name": input("ENTER A NAME: "),
    "email": input("ENTER VALID EMAIL ID: "),
    "age": int(input("ENTER AGE: "))
}


student = StudentRegi(**data)

print(student)