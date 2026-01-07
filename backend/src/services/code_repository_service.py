from typing import List, Optional
from ..models.code_repository import CodeRepository

class CodeRepositoryService:
    """
    Service class for handling CodeRepository-related operations.
    """
    
    def __init__(self):
        # In a real implementation, this would connect to a database
        self.code_repositories: List[CodeRepository] = []
    
    async def create_code_repository(self, code_repo: CodeRepository) -> CodeRepository:
        """
        Create a new code repository.
        """
        self.code_repositories.append(code_repo)
        return code_repo
    
    async def get_code_repository_by_id(self, repo_id: str) -> Optional[CodeRepository]:
        """
        Retrieve a code repository by its ID.
        """
        for repo in self.code_repositories:
            if repo.id == repo_id:
                return repo
        return None
    
    async def get_code_repositories_by_language(self, language: str) -> List[CodeRepository]:
        """
        Retrieve all code repositories for a specific programming language.
        """
        return [repo for repo in self.code_repositories if repo.language == language]
    
    async def update_code_repository(self, repo_id: str, updated_repo: CodeRepository) -> Optional[CodeRepository]:
        """
        Update an existing code repository.
        """
        for i, repo in enumerate(self.code_repositories):
            if repo.id == repo_id:
                self.code_repositories[i] = updated_repo
                return updated_repo
        return None
    
    async def delete_code_repository(self, repo_id: str) -> bool:
        """
        Delete a code repository by its ID.
        """
        for i, repo in enumerate(self.code_repositories):
            if repo.id == repo_id:
                del self.code_repositories[i]
                return True
        return False