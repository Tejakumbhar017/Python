from dataclasses import dataclass

@dataclass
class AssessmentScore:
    id: int
    student_id: int
    rubric_id: int
    score: int