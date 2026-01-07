from typing import List, Optional
from ..models import Figure

class FigureService:
    """
    Service class for handling figure-related business logic
    """
    
    def __init__(self):
        # In a real implementation, this would connect to a database
        self.figures: List[Figure] = []
    
    async def get_figure_by_id(self, figure_id: str) -> Optional[Figure]:
        """
        Retrieve a figure by its ID
        """
        for figure in self.figures:
            if figure.id == figure_id:
                return figure
        return None
    
    async def get_figures_by_chapter(self, chapter_id: str) -> List[Figure]:
        """
        Retrieve all figures associated with a specific chapter
        """
        # This would be implemented based on how figures are linked to chapters
        # For now, this is a placeholder
        return [fig for fig in self.figures]
    
    async def get_all_figures(self) -> List[Figure]:
        """
        Retrieve all figures
        """
        return self.figures
    
    async def create_figure(self, figure: Figure) -> Figure:
        """
        Create a new figure
        """
        self.figures.append(figure)
        return figure
    
    async def update_figure(self, figure_id: str, figure_data: Figure) -> Optional[Figure]:
        """
        Update an existing figure
        """
        for i, figure in enumerate(self.figures):
            if figure.id == figure_id:
                self.figures[i] = figure_data
                return figure_data
        return None
    
    async def delete_figure(self, figure_id: str) -> bool:
        """
        Delete a figure by ID
        """
        for i, figure in enumerate(self.figures):
            if figure.id == figure_id:
                del self.figures[i]
                return True
        return False