from pydantic import BaseModel
from typing import List

class UserProgress(BaseModel):
    chapterId: str
    completionPercentage: float  # 0-100
    lastAccessed: str  # datetime as string
    notes: List[str] = []