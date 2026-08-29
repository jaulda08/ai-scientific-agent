"""Base class for LLM integrations."""

from abc import ABC, abstractmethod
from typing import Optional, Dict, Any


class BaseLLM(ABC):
    """Abstract base class for LLM integrations."""

    def __init__(self, model: str, temperature: float = 0.7, **kwargs):
        """Initialize the LLM.
        
        Args:
            model: Model name/identifier
            temperature: Temperature parameter for generation
            **kwargs: Additional parameters
        """
        self.model = model
        self.temperature = temperature
        self.kwargs = kwargs
    
    @abstractmethod
    def generate(self, prompt: str, **kwargs) -> str:
        """Generate text using the LLM.
        
        Args:
            prompt: Input prompt
            **kwargs: Additional parameters
            
        Returns:
            Generated text
        """
        pass
    
    @abstractmethod
    def chat(self, messages: list, **kwargs) -> str:
        """Generate text using chat interface.
        
        Args:
            messages: List of message dictionaries
            **kwargs: Additional parameters
            
        Returns:
            Generated response
        """
        pass
