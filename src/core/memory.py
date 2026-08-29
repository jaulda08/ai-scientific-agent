"""Memory management system for the Scientific Agent."""

import uuid
from typing import Dict, Any, List
from datetime import datetime
from collections import defaultdict


class Memory:
    """Memory system for storing and retrieving task information."""

    def __init__(self):
        """Initialize the memory system."""
        self.tasks: Dict[str, Dict[str, Any]] = {}
        self.results: Dict[str, Dict[str, Any]] = {}
        self.history: List[Dict[str, Any]] = []
    
    def store_task(self, task_data: Dict[str, Any]) -> str:
        """Store a task in memory.
        
        Args:
            task_data: Task information
            
        Returns:
            Task ID
        """
        task_id = str(uuid.uuid4())
        self.tasks[task_id] = task_data
        self.history.append({
            "type": "task",
            "task_id": task_id,
            "timestamp": datetime.now().isoformat(),
        })
        return task_id
    
    def store_result(self, task_id: str, result: Dict[str, Any]) -> None:
        """Store result of a task.
        
        Args:
            task_id: ID of the task
            result: Result information
        """
        self.results[task_id] = result
        self.history.append({
            "type": "result",
            "task_id": task_id,
            "timestamp": datetime.now().isoformat(),
        })
    
    def get_task(self, task_id: str) -> Dict[str, Any]:
        """Retrieve a task from memory.
        
        Args:
            task_id: ID of the task
            
        Returns:
            Task information
        """
        return self.tasks.get(task_id, {})
    
    def get_result(self, task_id: str) -> Dict[str, Any]:
        """Retrieve result of a task.
        
        Args:
            task_id: ID of the task
            
        Returns:
            Result information
        """
        return self.results.get(task_id, {})
    
    def get_summary(self) -> Dict[str, Any]:
        """Get a summary of memory contents.
        
        Returns:
            Summary dictionary
        """
        return {
            "total_tasks": len(self.tasks),
            "total_results": len(self.results),
            "history_length": len(self.history),
            "tasks": list(self.tasks.keys()),
            "results": list(self.results.keys()),
        }
    
    def clear(self) -> None:
        """Clear all memory."""
        self.tasks.clear()
        self.results.clear()
        self.history.clear()
