from fastapi import APIRouter, Request

from app.schemas.rubric_schema import RubricCreate, RubricResponse

router = APIRouter(
    prefix="/api/rubrics",
    tags=["Rubrics"]
)


@router.post("/", response_model=RubricResponse)
def create_rubric(rubric: RubricCreate, request: Request):

    service = request.app.state.rubric_service

    return service.create_rubric(rubric)


@router.get("/")
def get_all_rubrics(request: Request):

    service = request.app.state.rubric_service

    return service.get_all_rubrics()