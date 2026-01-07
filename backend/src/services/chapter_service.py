from typing import List, Optional
from ..models.chapter import Chapter

class ChapterService:
    """
    Service class for handling Chapter-related operations.
    """
    
    def __init__(self):
        # In a real implementation, this would connect to a database
        self.chapters: List[Chapter] = []
    
    async def create_chapter(self, chapter: Chapter) -> Chapter:
        """
        Create a new chapter.
        """
        self.chapters.append(chapter)
        return chapter
    
    async def get_chapter_by_id(self, chapter_id: str) -> Optional[Chapter]:
        """
        Retrieve a chapter by its ID.
        """
        for chapter in self.chapters:
            if chapter.id == chapter_id:
                return chapter
        return None
    
    async def get_chapters_by_part(self, part: str) -> List[Chapter]:
        """
        Retrieve all chapters belonging to a specific part.
        """
        return [chapter for chapter in self.chapters if chapter.part == part]
    
    async def update_chapter(self, chapter_id: str, updated_chapter: Chapter) -> Optional[Chapter]:
        """
        Update an existing chapter.
        """
        for i, chapter in enumerate(self.chapters):
            if chapter.id == chapter_id:
                self.chapters[i] = updated_chapter
                return updated_chapter
        return None
    
    async def delete_chapter(self, chapter_id: str) -> bool:
        """
        Delete a chapter by its ID.
        """
        for i, chapter in enumerate(self.chapters):
            if chapter.id == chapter_id:
                del self.chapters[i]
                return True
        return False