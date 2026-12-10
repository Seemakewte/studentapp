from email.mime import message

from fastapi import Request
from fastapi.responses import JSONResponse
from starlette import status
from exceptions import StudentNotFoundException,StudentAlreadyExistsException,InvalidStudentDataException

def student_not_found_handler(request:Request,exc:StudentNotFoundException):
    return JSONResponse(status_code=404,content="student not found")
def student_already_exists_handler(request:Request,exc:StudentAlreadyExistsException):
    return JSONResponse(status_code=409,content="student already exist")
def invalid_student_data_handler(request:Request,exc:InvalidStudentDataException):
    return JSONResponse(status_code=400,content=exc.message)

def global_error_handler(request:Request,exc:Exception):
    return JSONResponse(status_code=500,content="something went wrong ")