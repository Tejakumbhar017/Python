from pydantic import BaseModel, Field
from datetime import datetime


class StudentCreate(BaseModel):
    student_name: str = Field(min_length=2, max_length=100)
    topic: str = Field(min_length=2, max_length=100)
    evaluate_mentor: str = Field(min_length=2, max_length=100)
    assessment_date: datetime = Field(default_factory=datetime.now)

class StudentResponse(BaseModel):
    
    student_id: int
