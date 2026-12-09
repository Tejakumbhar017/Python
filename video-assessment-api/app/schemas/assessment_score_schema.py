from pydantic import BaseModel,Field

class AssessmentScoreCreate(BaseModel):

    student_id: int
    rubric_id: int
    score: int = Field(ge=0)


class AssessmentScoreResponse(BaseModel):

    id: int
    student_id: int
    rubric_id: int
    
