from pydantic import BaseModel
from typing import List, Optional
from enum import Enum
from .user_preferences import UserPreferences
from .user_progress import UserProgress

class UserRole(str, Enum):
    student = "student"
    practitioner = "practitioner"
    enthusiast = "enthusiast"

class User(BaseModel):
    id: str
    email: str
    role: UserRole
    background: str
    password: Optional[str] = None  # Hashed password
    preferences: Optional[UserPreferences] = None
    progress: List[UserProgress] = []