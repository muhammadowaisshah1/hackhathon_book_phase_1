from typing import List, Optional
from ..models import HardwareComponentModel

class HardwareComponentService:
    """
    Service class for handling hardware component-related business logic
    """
    
    def __init__(self):
        # In a real implementation, this would connect to a database
        self.components: List[HardwareComponentModel] = []
    
    async def get_component_by_id(self, component_id: str) -> Optional[HardwareComponentModel]:
        """
        Retrieve a hardware component by its ID
        """
        for component in self.components:
            if component.name == component_id:  # Using name as ID for simplicity
                return component
        return None
    
    async def get_components_by_vendor(self, vendor: str) -> List[HardwareComponentModel]:
        """
        Retrieve all hardware components from a specific vendor
        """
        return [comp for comp in self.components if comp.recommended_vendor == vendor]
    
    async def get_all_components(self) -> List[HardwareComponentModel]:
        """
        Retrieve all hardware components
        """
        return self.components
    
    async def create_component(self, component: HardwareComponentModel) -> HardwareComponentModel:
        """
        Create a new hardware component
        """
        self.components.append(component)
        return component
    
    async def update_component(self, component_id: str, component_data: HardwareComponentModel) -> Optional[HardwareComponentModel]:
        """
        Update an existing hardware component
        """
        for i, component in enumerate(self.components):
            if component.name == component_id:  # Using name as ID for simplicity
                self.components[i] = component_data
                return component_data
        return None
    
    async def delete_component(self, component_id: str) -> bool:
        """
        Delete a hardware component by ID
        """
        for i, component in enumerate(self.components):
            if component.name == component_id:  # Using name as ID for simplicity
                del self.components[i]
                return True
        return False