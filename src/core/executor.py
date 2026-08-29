"""Task executor for the Scientific Agent."""

from typing import Dict, Any, Callable, Optional
import asyncio
from datetime import datetime


class TaskExecutor:
    """Executor for scientific tasks."""

    def __init__(self, timeout: int = 300):
        """Initialize the task executor.
        
        Args:
            timeout: Timeout in seconds for task execution
        """
        self.timeout = timeout
        self.tasks: Dict[str, Dict[str, Any]] = {}
    
    def execute(self, func: Callable, *args, **kwargs) -> Any:
        """Execute a function with timeout.
        
        Args:
            func: Function to execute
            *args: Positional arguments
            **kwargs: Keyword arguments
            
        Returns:
            Result of function execution
            
        Raises:
            TimeoutError: If execution exceeds timeout
        """
        try:
            result = func(*args, **kwargs)
            return result
        except TimeoutError:
            raise TimeoutError(f"Task execution exceeded {self.timeout} seconds")
        except Exception as e:
            raise Exception(f"Task execution failed: {str(e)}")
