from typing import List, Optional
from ..models import HardwareSetupGuideModel

class HardwareSetupGuideService:
    """
    Service class for handling hardware setup guide-related business logic
    """
    
    def __init__(self):
        # In a real implementation, this would connect to a database
        self.guides: List[HardwareSetupGuideModel] = []
    
    async def get_guide_by_id(self, guide_id: str) -> Optional[HardwareSetupGuideModel]:
        """
        Retrieve a hardware setup guide by its ID
        """
        for guide in self.guides:
            if guide.id == guide_id:
                return guide
        return None
    
    async def get_guides_by_tier(self, tier: str) -> List[HardwareSetupGuideModel]:
        """
        Retrieve all hardware setup guides for a specific tier
        """
        return [guide for guide in self.guides if guide.tier == tier]
    
    async def get_all_guides(self) -> List[HardwareSetupGuideModel]:
        """
        Retrieve all hardware setup guides
        """
        return self.guides
    
    async def create_guide(self, guide: HardwareSetupGuideModel) -> HardwareSetupGuideModel:
        """
        Create a new hardware setup guide
        """
        self.guides.append(guide)
        return guide
    
    async def update_guide(self, guide_id: str, guide_data: HardwareSetupGuideModel) -> Optional[HardwareSetupGuideModel]:
        """
        Update an existing hardware setup guide
        """
        for i, guide in enumerate(self.guides):
            if guide.id == guide_id:
                self.guides[i] = guide_data
                return guide_data
        return None
    
    async def delete_guide(self, guide_id: str) -> bool:
        """
        Delete a hardware setup guide by ID
        """
        for i, guide in enumerate(self.guides):
            if guide.id == guide_id:
                del self.guides[i]
                return True
        return False