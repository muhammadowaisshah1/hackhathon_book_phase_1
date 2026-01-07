from pydantic import BaseModel

class NotificationSettings(BaseModel):
    emailNotifications: bool
    chapterUpdates: bool
    newContent: bool