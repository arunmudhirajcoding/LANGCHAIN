from typing import Optional
from pydantic import BaseModel,EmailStr,Field

class Student(BaseModel):
    name: str
    email:EmailStr
    age: Optional[int]=None
    cgpa: float = Field(gt=0,lt=10, default = 4, description="CGPA of the student")

new_student = {'name':"20",'email':'arun@2.com','age':20,'cgpa':1}
# new_student = {'name':"20",'email':'arun@2.com','age':20,'cgpa':20} --> give validation error using pydantic

# new_student = {'name':"arun"}
student = Student(**new_student)

print(type(student))
print(student)
print(dict(student))
print(type(dict(student)))
print(student.age)
