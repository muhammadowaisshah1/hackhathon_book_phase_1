from pydantic import BaseModel
from typing import List

class CodeRepository(BaseModel):
    id: str
    title: str
    description: str
    language: str
    framework: str
    files: List[str]
    dependencies: List[str]
    instructions: str
    verificationStatus: str  # 'unverified', 'verified', 'peerReviewed'