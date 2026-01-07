from typing import List, Optional
from ..models import User

class UserService:
    """
    Service class for handling user-related business logic
    """
    
    def __init__(self):
        # In a real implementation, this would connect to a database
        self.users: List[User] = []
    
    async def get_user_by_id(self, user_id: str) -> Optional[User]:
        """
        Retrieve a user by their ID
        """
        for user in self.users:
            if user.id == user_id:
                return user
        return None
    
    async def get_user_by_email(self, email: str) -> Optional[User]:
        """
        Retrieve a user by their email
        """
        for user in self.users:
            if user.email == email:
                return user
        return None
    
    async def get_all_users(self) -> List[User]:
        """
        Retrieve all users
        """
        return self.users
    
    async def create_user(self, user: User) -> User:
        """
        Create a new user
        """
        self.users.append(user)
        return user
    
    async def update_user(self, user_id: str, user_data: User) -> Optional[User]:
        """
        Update an existing user
        """
        for i, user in enumerate(self.users):
            if user.id == user_id:
                self.users[i] = user_data
                return user_data
        return None
    
    async def delete_user(self, user_id: str) -> bool:
        """
        Delete a user by ID
        """
        for i, user in enumerate(self.users):
            if user.id == user_id:
                del self.users[i]
                return True
        return False