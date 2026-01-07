from typing import List, Optional
from ..models.module import Module

class ModuleService:
    """
    Service class for handling Module-related operations.
    """
    
    def __init__(self):
        # In a real implementation, this would connect to a database
        self.modules: List[Module] = []
    
    async def create_module(self, module: Module) -> Module:
        """
        Create a new module.
        """
        self.modules.append(module)
        return module
    
    async def get_module_by_id(self, module_id: str) -> Optional[Module]:
        """
        Retrieve a module by its ID.
        """
        for module in self.modules:
            if module.id == module_id:
                return module
        return None
    
    async def get_all_modules(self) -> List[Module]:
        """
        Retrieve all modules.
        """
        return self.modules
    
    async def update_module(self, module_id: str, updated_module: Module) -> Optional[Module]:
        """
        Update an existing module.
        """
        for i, module in enumerate(self.modules):
            if module.id == module_id:
                self.modules[i] = updated_module
                return updated_module
        return None
    
    async def delete_module(self, module_id: str) -> bool:
        """
        Delete a module by its ID.
        """
        for i, module in enumerate(self.modules):
            if module.id == module_id:
                del self.modules[i]
                return True
        return False