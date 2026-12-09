from fastapi import APIRouter, Request

from app.schemas.assessment_score_schema import (
    AssessmentScoreCreate,
    AssessmentScoreResponse
)

router = APIRouter(
    prefix="/api/assessment-scores",
    tags=["Assessment Scores"]
)


@router.post("/", response_model=AssessmentScoreResponse)
def create_score(score: AssessmentScoreCreate, request: Request):

    service = request.app.state.assessment_score_service

    return service.create_score(score)


@router.get("/")
def get_all_scores(request: Request):

    service = request.app.state.assessment_score_service

    return service.get_all_scores()