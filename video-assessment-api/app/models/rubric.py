from dataclasses import dataclass
from typing import Optional

@dataclass
class Rubric:
    rubric_id: Optional[int]
    student_id: int
    depth_of_understanding: Optional[int]
    practical_demonstration: Optional[int]
    problem_solving_ability: Optional[int]
    content_composition: Optional[int]
    storytelling_ability: Optional[int]
    communication_skills: Optional[int]
    presentation_and_confidence: Optional[int]
    visual_and_video_quality: Optional[int]
    ai_literacy_and_independent_thinking: Optional[int]
    professionalism_and_audience_engagement: Optional[int]
    max_marks: Optional[int] = 100