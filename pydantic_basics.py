#pydantic funda,ental
#pip install pydantic

#step1 = 


bad_student = {
    "name"  :"",
    "age"   :"Twenty",
    "marks" :150,
    "email" :"not-an-email"
}
# print(bad_student)


from pydantic import BaseModel,Field, EmailStr, field_validator,computed_field,Query
from pydantic import BaseModel, field_validator,Field
# class SimpleStudent(BaseModel):
#     name : str
#     age: int
#     marks: int


# s = SimpleStudent(name="utkarsh dwivedi",age = "twenty one", marks= 40)
# print(s.name, s.age, s.marks)


"""
Step 3 - FIELD() RULES
gt = greater than               lt = less than
ge = greater or equal          le = less or equal
step4) computated feild
"""
class RuleStudent(BaseModel):
    name    : str = Field(..., min_length=2, max_length=50)     #... = required
    age     : int = Field(..., gt=0, lt=100)                    #1 to 99
    marks   : int = Field(..., gt=0, le=100)                    #0 to 100
    course  : str = "Python"                                    #default value -> Python
    phone   : str | None = None                                 #Optional field can be empty

s = RuleStudent(name="Rohan Verma", age=21, marks=77)
print(s.name)
print(s.age)
print(s.marks)
print(s.course)

#emialstr

class EmailStudent(BaseModel):
    name :  str
    email: EmailStr


s = EmailStudent(name="Utkarsh dwivedi", email="bkutkars@gmail.com") 
print(s.name)
print(s.email)   

"""
step -5  final student model
1) feild validator -> our own custom rule

"""

class Student(BaseModel):
    id      : str = Field(..., examples=["S001"])
    name    : str = Field(..., min_length=2, max_length=50)
    age     : int = Field(..., gt=0, le=100)
    course  : str = Field(..., max_length=50)
    marks   : int = Field(..., ge=0, le=100)
    email   : EmailStr


    @field_validator("name")#name=Kabir singh
    @classmethod
    def check_name(cls, value):
        if not value.replace(" ", "").isalpha():
            raise ValueError("Name must contain only letters and spaces")
        
        return value.title()

    @computed_field
    @property
    def grade(self) -> str:
        if self.marks >= 90:
            return "A+"
        elif self.marks >= 80:
            return "A"
        elif self.marks >= 70:
            return "B"
        elif self.marks >= 60:
            return "C"
        else:
            return "F"




s = Student(id="S001",
            name="utkarsh dwivedi",
            age = 21,
            course= "python",
            marks=88,
            email="bkutkars@gmail.com")



print(s.id)
print(s.name)
print(s.age)
print(s.course)
print(s.email)
print(s.grade)

"""
step 6) model dump()
turn a model back into python dictorianry

"""


import json
with open("student.json","r") as file:
    raw = json.load(file)

print(raw)     


for student_id, info in raw.items():
    s = Student(id = student_id, **info)
    print(s.id,s.name,s.grade)




