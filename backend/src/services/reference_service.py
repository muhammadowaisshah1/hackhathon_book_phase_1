from typing import List, Optional
from ..models import Reference

class ReferenceService:
    """
    Service class for handling reference-related business logic
    """
    
    def __init__(self):
        # In a real implementation, this would connect to a database
        self.references: List[Reference] = []
    
    async def get_reference_by_id(self, reference_id: str) -> Optional[Reference]:
        """
        Retrieve a reference by its ID
        """
        for reference in self.references:
            if reference.id == reference_id:
                return reference
        return None
    
    async def get_references_by_chapter(self, chapter_id: str) -> List[Reference]:
        """
        Retrieve all references associated with a specific chapter
        """
        # This would be implemented based on how references are linked to chapters
        # For now, this is a placeholder
        return [ref for ref in self.references]
    
    async def get_all_references(self) -> List[Reference]:
        """
        Retrieve all references
        """
        return self.references
    
    async def create_reference(self, reference: Reference) -> Reference:
        """
        Create a new reference
        """
        self.references.append(reference)
        return reference
    
    async def update_reference(self, reference_id: str, reference_data: Reference) -> Optional[Reference]:
        """
        Update an existing reference
        """
        for i, reference in enumerate(self.references):
            if reference.id == reference_id:
                self.references[i] = reference_data
                return reference_data
        return None
    
    async def delete_reference(self, reference_id: str) -> bool:
        """
        Delete a reference by ID
        """
        for i, reference in enumerate(self.references):
            if reference.id == reference_id:
                del self.references[i]
                return True
        return False