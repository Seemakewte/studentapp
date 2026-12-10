from fastapi import FastAPI,status, HTTPException
from fastapi.params import Depends
from sqlalchemy import or_
from sqlalchemy.orm import Session
from database import Base, engine, SessionLocal, get_db
from models import Student
from schemas import StudentSchema
from exceptions import StudentNotFoundException,StudentAlreadyExistsException,InvalidStudentDataException
from exception_handlers import student_not_found_handler,student_already_exists_handler,invalid_student_data_handler,global_error_handler



app = FastAPI()

Base.metadata.create_all(bind=engine)

#register exception handler
app.add_exception_handler(StudentNotFoundException,student_not_found_handler)
app.add_exception_handler(StudentAlreadyExistsException,student_already_exists_handler)
app.add_exception_handler(InvalidStudentDataException,invalid_student_data_handler)
app.add_exception_handler(Exception,global_error_handler)


@app.post("/students",status_code=status.HTTP_201_CREATED)
def add_student(student: StudentSchema,db:Session=Depends(get_db)):

    existing_student=db.query(Student).filter(Student.id==student.id).first()
    if existing_student:
        raise StudentAlreadyExistsException("student already exist")
    new_student=Student(id=student.id,name=student.name,age=student.age,course=student.course)
    db.add(new_student)
    db.commit()
    db.refresh(new_student)
    return   new_student

@app.get("/students", status_code=status.HTTP_200_OK)
def read_student(db:Session=Depends(get_db())):
    session = SessionLocal()
    students = session.query(Student).all()
    session.close()
    return {"students":students}

@app.get("/students/{student_id}",status_code=status.HTTP_200_OK)
def get_student(student_id:int,db:Session=Depends(get_db)):
    student= db.query(Student).filter(Student.id==student_id).first()

    if student is None:
        raise StudentNotFoundException("student not found")
    return student

#delete
@app.delete("/students/{student_id}",status_code=status.HTTP_200_OK)
def delete_student(student_id:int, db:Session=Depends(get_db)):
    student=db.query(Student).filter(Student.id==student_id).first()

    if student is None:
        raise StudentNotFoundException("student not found ")
    db.delete(student)
    db.commit()
    return {
        "message": "Student deleted successfully",
        "student": student
    }

#put = update student
@app.put("/students/{student_id}",status_code=status.HTTP_200_OK)
def update_student(student_id:int,student:StudentSchema,db:Session=Depends(get_db)):


    existing_student=db.query(Student).filter(Student.id==student_id).first()
    if existing_student is None:
        raise StudentNotFoundException("Student not found ")

    existing_student.name = student.name
    existing_student.age = student.age
    existing_student.course = student.course

    db.commit()
    db.refresh(existing_student)


    return {
        "message": "Student updated successfully",
        "student": existing_student
    }

