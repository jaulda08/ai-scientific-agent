"""Base skill class for all scientific skills."""

from abc import ABC, abstractmethod
from typing import Dict, Any, Optional
from datetime import datetime


class BaseSkill(ABC):
    """Abstract base class for scientific skills."""

    def __init__(self, name: str, description: str = ""):
        """Initialize the skill.
        
        Args:
            name: Skill name
            description: Skill description
        """
        self.name = name
        self.description = description
        self.created_at = datetime.now()
    
    @abstractmethod
    def execute(self, **kwargs) -> Dict[str, Any]:
        """Execute the skill.
        
        Args:
            **kwargs: Skill-specific parameters
            
        Returns:
            Result dictionary
        """
        pass
    
    def validate_parameters(self, params: Dict[str, Any], required: list) -> bool:
        """Validate required parameters.
        
        Args:
            params: Parameter dictionary
            required: List of required parameter names
            
        Returns:
            True if all required parameters are present
        """
        return all(param in params for param in required)
    
    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(name='{self.name}')"
