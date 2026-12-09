from fastapi import APIRouter, Request
from app.schemas.student_schema import StudentCreate, StudentResponse

router = APIRouter(prefix="/api/students",tags=["Students"])


@router.post("/", response_model=StudentResponse)
def create_student(student: StudentCreate, request: Request):

    service = request.app.state.student_service

    return service.create_student(student)


@router.get("/")
def get_all_students(request: Request):

    service = request.app.state.student_service

    return service.get_all_students()