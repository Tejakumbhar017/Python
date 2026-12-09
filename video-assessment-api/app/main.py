from fastapi import FastAPI

from app.api.routes.student_routes import router as student_router
from app.api.routes.rubric_routes import router as rubric_router
from app.api.routes.assessment_routes import router as assessment_score_router
from app.api.routes.result_routes import router as result_router

from app.repositories.student_repository import StudentRepository
from app.repositories.rubric_repository import RubricRepository
from app.repositories.assessment_repository import AssessmentScoreRepository
from app.repositories.result_repository import ResultRepository

from app.services.student_service import StudentService
from app.services.rubric_services import RubricService
from app.services.assessment_service import AssessmentScoreService
from app.services.result_service import ResultService


app = FastAPI(
    title="TFLCoMentor Assessment API",
    description="Student Assessment Management REST API",
    version="1.0"
)


# Create shared application dependencies

student_repository = StudentRepository()
rubric_repository = RubricRepository()
assessment_score_repository = AssessmentScoreRepository()
result_repository = ResultRepository()


app.state.student_service = StudentService(student_repository)
app.state.rubric_service = RubricService(rubric_repository)
app.state.assessment_score_service = AssessmentScoreService(assessment_score_repository)
app.state.result_service = ResultService(result_repository)


# Register API routes

app.include_router(student_router)
app.include_router(rubric_router)
app.include_router(assessment_score_router)
app.include_router(result_router)


@app.get("/")
def home():
    return {
        "application": "TFLCoMentor Assessment",
        "message": "Welcome to TFLCoMentor Assessment REST API",
        "docs": "/docs"
    }