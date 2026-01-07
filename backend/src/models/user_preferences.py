from pydantic import BaseModel
from typing import Optional
from .notification_settings import NotificationSettings
from ..models.entities import DifficultyLevel

class UserPreferences(BaseModel):
    language: str
    theme: str
    difficultyLevel: DifficultyLevel
    notificationSettings: Optional[NotificationSettings] = None