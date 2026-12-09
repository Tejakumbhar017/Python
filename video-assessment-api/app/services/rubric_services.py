from app.models.rubric import Rubric
from app.schemas.rubric_schema import RubricCreate, RubricResponse
from app.repositories.rubric_repository import RubricRepository


class RubricService:

    def __init__(self, repository : RubricRepository):
        self.repository = repository

    def create_rubric(self, rubric_data: RubricCreate):

        rubric = Rubric(
            rubric_id=None,
            student_id=rubric_data.student_id,
            depth_of_understanding=rubric_data.depth_of_understanding,
            practical_demonstration=rubric_data.practical_demonstration,
            problem_solving_ability=rubric_data.problem_solving_ability,
            content_composition=rubric_data.content_composition,
            storytelling_ability=rubric_data.storytelling_ability,
            communication_skills=rubric_data.communication_skills,
            presentation_and_confidence=rubric_data.presentation_and_confidence,
            visual_and_video_quality=rubric_data.visual_and_video_quality,
            ai_literacy_and_independent_thinking=rubric_data.ai_literacy_and_independent_thinking,
            professionalism_and_audience_engagement=rubric_data.professionalism_and_audience_engagement,
            max_marks=rubric_data.max_marks
        )

        

        rubric_id = self.repository.create_rubric(rubric)

        return RubricResponse(
            rubric_id=rubric_id,
            student_id=rubric_data.student_id
        )

    def get_all_rubrics(self):

        return self.repository.get_all_rubrics()