class StudentNotFoundException(Exception):
    def __init__(self,student_id):
        self.student_id=student_id

class StudentAlreadyExistsException(Exception):
    def __init__(self,student_id):
        self.student_id= student_id

class InvalidStudentDataException(Exception):
    def __init__(self,message):
        self.message=message