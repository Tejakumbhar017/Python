from app.models.student import Student
from app.schemas.student_schema import StudentCreate, StudentResponse
from app.repositories.student_repository import StudentRepository


class StudentService:

    def __init__(self, repository: StudentRepository):
        self.repository = repository

    def create_student(self, student_data: StudentCreate):

        student = Student(
            student_id=None,
            student_name=student_data.student_name,
            topic=student_data.topic,
            evaluate_mentor=student_data.evaluate_mentor,
            assessment_date=student_data.assessment_date
        )

        

        student_id = self.repository.create_student(student)

        return StudentResponse(
            student_id=student_id
        )

    def get_all_students(self):

        return self.repository.get_all_students()