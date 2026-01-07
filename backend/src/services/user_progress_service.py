from typing import List, Optional
from ..models import UserProgressModel

class UserProgressService:
    """
    Service class for handling user progress-related business logic
    """
    
    def __init__(self):
        # In a real implementation, this would connect to a database
        self.progress_records: dict[str, List[UserProgressModel]] = {}  # Using user_id as key
    
    async def get_progress_by_user_id(self, user_id: str) -> List[UserProgressModel]:
        """
        Retrieve user progress by user ID
        """
        return self.progress_records.get(user_id, [])
    
    async def get_progress_by_chapter(self, user_id: str, chapter_id: str) -> Optional[UserProgressModel]:
        """
        Retrieve progress for a specific chapter for a user
        """
        user_progress = self.progress_records.get(user_id, [])
        for progress in user_progress:
            if progress.chapter_id == chapter_id:
                return progress
        return None
    
    async def update_progress(self, user_id: str, chapter_id: str, progress_data: UserProgressModel) -> UserProgressModel:
        """
        Update user progress for a specific chapter
        """
        if user_id not in self.progress_records:
            self.progress_records[user_id] = []
        
        # Check if progress record already exists
        for i, progress in enumerate(self.progress_records[user_id]):
            if progress.chapter_id == chapter_id:
                self.progress_records[user_id][i] = progress_data
                return progress_data
        
        # If not found, add new progress record
        self.progress_records[user_id].append(progress_data)
        return progress_data
    
    async def create_progress(self, user_id: str, progress: UserProgressModel) -> UserProgressModel:
        """
        Create a new progress record for a user
        """
        if user_id not in self.progress_records:
            self.progress_records[user_id] = []
        
        self.progress_records[user_id].append(progress)
        return progress
    
    async def delete_progress(self, user_id: str, chapter_id: str) -> bool:
        """
        Delete progress record for a specific chapter for a user
        """
        if user_id in self.progress_records:
            for i, progress in enumerate(self.progress_records[user_id]):
                if progress.chapter_id == chapter_id:
                    del self.progress_records[user_id][i]
                    return True
        return False