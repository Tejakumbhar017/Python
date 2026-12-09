from dataclasses import dataclass

@dataclass
class Result:
    result_id: int
    student_id: int
    total_score: int
    result_title: str
    mentor_feedback: str