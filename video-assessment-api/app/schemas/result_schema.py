from pydantic import BaseModel, Field


class ResultCreate(BaseModel):
    student_id: int
    total_score: int
    result_title: str = Field(min_length=2, max_length=100)
    mentor_feedback: str = Field(min_length=2, max_length=100)

class ResultResponse(BaseModel):
    
    result_id: int
    student_id: int
    