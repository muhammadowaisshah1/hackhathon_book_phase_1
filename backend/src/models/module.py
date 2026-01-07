from pydantic import BaseModel
from typing import List
from .chapter import Chapter  # Import the Chapter model

class Module(BaseModel):
    id: str
    title: str
    description: str
    chapters: List[Chapter] = []
    learningOutcomes: List[str]
    duration: int  # estimated duration in weeks