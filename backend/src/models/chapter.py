from pydantic import BaseModel
from typing import List, Optional
from enum import Enum

class DifficultyLevel(str, Enum):
    beginner = "beginner"
    intermediate = "intermediate"
    advanced = "advanced"

class Chapter(BaseModel):
    id: str
    title: str
    content: str
    part: str
    number: int
    objectives: List[str]
    prerequisites: List[str]
    # Using string references to avoid circular import issues
    codeExamples: List[dict] = []  # Will reference CodeRepository
    figures: List[dict] = []      # Will reference Figure
    references: List[dict] = []   # Will reference Reference
    difficulty: DifficultyLevel
    estimatedTime: int