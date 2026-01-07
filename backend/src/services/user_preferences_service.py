from typing import List, Optional
from ..models import UserPreferencesModel

class UserPreferencesService:
    """
    Service class for handling user preferences-related business logic
    """
    
    def __init__(self):
        # In a real implementation, this would connect to a database
        self.preferences: dict[str, UserPreferencesModel] = {}  # Using user_id as key
    
    async def get_preferences_by_user_id(self, user_id: str) -> Optional[UserPreferencesModel]:
        """
        Retrieve user preferences by user ID
        """
        return self.preferences.get(user_id)
    
    async def update_preferences(self, user_id: str, preferences: UserPreferencesModel) -> UserPreferencesModel:
        """
        Update user preferences
        """
        self.preferences[user_id] = preferences
        return preferences
    
    async def create_preferences(self, user_id: str, preferences: UserPreferencesModel) -> UserPreferencesModel:
        """
        Create user preferences
        """
        self.preferences[user_id] = preferences
        return preferences
    
    async def delete_preferences(self, user_id: str) -> bool:
        """
        Delete user preferences by user ID
        """
        if user_id in self.preferences:
            del self.preferences[user_id]
            return True
        return False