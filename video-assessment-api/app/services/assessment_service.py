from app.models.assessment_score import AssessmentScore
from app.schemas.assessment_score_schema import (AssessmentScoreCreate,AssessmentScoreResponse)
from app.repositories.assessment_repository import AssessmentScoreRepository


class AssessmentScoreService:

    def __init__(self, repository : AssessmentScoreRepository):
        self.repository = repository

    def create_score(self, score_data: AssessmentScoreCreate):

        assessment_score = AssessmentScore(
            id=None,
            student_id=score_data.student_id,
            rubric_id=score_data.rubric_id,
            score=score_data.score
        )

       

        score_id = self.repository.create_score(assessment_score)

        return AssessmentScoreResponse(
            id=score_id,
            student_id=score_data.student_id,
            rubric_id=score_data.rubric_id
        )

    def get_all_scores(self):

        return self.repository.get_all_scores()