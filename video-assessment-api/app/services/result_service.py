from app.models.result import Result
from app.schemas.result_schema import ResultCreate, ResultResponse
from app.repositories.result_repository import ResultRepository


class ResultService:

    def __init__(self, repository : ResultRepository):
        self.repository = repository

    def create_result(self, result_data: ResultCreate):

        result = Result(
            result_id=None,
            student_id=result_data.student_id,
            total_score=result_data.total_score,
            result_title=result_data.result_title,
            mentor_feedback=result_data.mentor_feedback
        )

        

        result_id = self.repository.create_result(result)

        return ResultResponse(
            result_id=result_id,
            student_id=result_data.student_id
        )

    def get_all_results(self):

        return self.repository.get_all_results()