from pydantic import BaseModel, Field
from typing import List

class EvaluationSchema(BaseModel):
    technical_depth: int = Field(description="Technical depth score 0-10")
    problem_solving: int = Field(description="Problem solving score 0-10")
    communication_clarity: int = Field(description="Communication clarity score 0-10")
    overall_score: str = Field(description="Score category like 'Excellent'")
    strengths: List[str] = Field(description="List of strengths")
    weaknesses: List[str] = Field(description="List of weaknesses")
    improvement_plan: str = Field(description="Detailed improvement plan")