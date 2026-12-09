
from pydantic import BaseModel,Field

class RubricCreate(BaseModel):

    student_id: int
    depth_of_understanding: int = Field(ge=0)
    practical_demonstration: int= Field(ge=0)
    problem_solving_ability: int = Field(ge=0)
    content_composition: int = Field(ge=0)
    storytelling_ability: int = Field(ge=0)
    communication_skills: int = Field(ge=0)
    presentation_and_confidence: int = Field(ge=0)
    visual_and_video_quality: int = Field(ge=0)
    ai_literacy_and_independent_thinking: int = Field(ge=0)
    professionalism_and_audience_engagement: int = Field(ge=0)
    max_marks: int = 100


class RubricResponse(BaseModel):

    rubric_id: int
    student_id: int
 
