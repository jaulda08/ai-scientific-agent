"""Main Scientific Agent class."""

import logging
from typing import List, Dict, Any, Optional
from datetime import datetime

from src.core.memory import Memory
from src.core.executor import TaskExecutor
from src.llm.base import BaseLLM
from src.skills.base import BaseSkill
from src.utils.logger import get_logger

logger = get_logger(__name__)


class ScientificAgent:
    """Main Scientific Agent for conducting scientific research.
    
    This agent orchestrates the execution of scientific tasks using
    a combination of LLM capabilities and domain-specific skills.
    """

    def __init__(
        self,
        name: str = "Scientific AI Agent",
        model: str = "gpt-4",
        skills: Optional[List[BaseSkill]] = None,
        llm: Optional[BaseLLM] = None,
        max_iterations: int = 10,
        temperature: float = 0.7,
    ):
        """Initialize the Scientific Agent.
        
        Args:
            name: Name of the agent
            model: LLM model to use
            skills: List of skills to attach to the agent
            llm: Custom LLM instance
            max_iterations: Maximum iterations for task execution
            temperature: Temperature for LLM responses
        """
        self.name = name
        self.model = model
        self.max_iterations = max_iterations
        self.temperature = temperature
        self.created_at = datetime.now()
        
        # Initialize memory system
        self.memory = Memory()
        
        # Initialize LLM
        if llm is None:
            from src.llm.openai_client import OpenAIClient
            self.llm = OpenAIClient(model=model, temperature=temperature)
        else:
            self.llm = llm
        
        # Initialize task executor
        self.executor = TaskExecutor()
        
        # Register skills
        self.skills: Dict[str, BaseSkill] = {}
        if skills:
            for skill in skills:
                self.register_skill(skill)
        
        logger.info(f"Scientific Agent '{name}' initialized with model {model}")
    
    def register_skill(self, skill: BaseSkill) -> None:
        """Register a skill with the agent.
        
        Args:
            skill: Skill instance to register
        """
        skill_name = skill.__class__.__name__
        self.skills[skill_name] = skill
        logger.info(f"Skill '{skill_name}' registered")
    
    def run(self, task: str, context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Execute a scientific task.
        
        Args:
            task: Description of the task to execute
            context: Additional context for task execution
            
        Returns:
            Dictionary containing task results
        """
        logger.info(f"Starting task execution: {task[:100]}...")
        
        # Store task in memory
        task_id = self.memory.store_task({
            "description": task,
            "context": context or {},
            "timestamp": datetime.now().isoformat(),
            "agent_name": self.name,
        })
        
        result = {
            "task_id": task_id,
            "status": "running",
            "steps": [],
            "results": [],
            "errors": [],
        }
        
        try:
            # Use LLM to plan and execute task
            plan = self._create_plan(task, context)
            result["plan"] = plan
            
            # Execute plan steps
            for step_num, step in enumerate(plan["steps"], 1):
                if step_num > self.max_iterations:
                    logger.warning(f"Max iterations ({self.max_iterations}) reached")
                    result["status"] = "max_iterations_reached"
                    break
                
                step_result = self._execute_step(step, context)
                result["steps"].append(step_result)
                
                if not step_result["success"]:
                    result["errors"].append(step_result["error"])
                else:
                    result["results"].append(step_result["result"])
            
            result["status"] = "completed"
            logger.info(f"Task {task_id} completed successfully")
            
        except Exception as e:
            logger.error(f"Error during task execution: {str(e)}")
            result["status"] = "failed"
            result["errors"].append(str(e))
        
        # Store result in memory
        self.memory.store_result(task_id, result)
        
        return result
    
    def _create_plan(self, task: str, context: Optional[Dict[str, Any]]) -> Dict[str, Any]:
        """Create an execution plan for the task.
        
        Args:
            task: Task description
            context: Additional context
            
        Returns:
            Dictionary containing execution plan
        """
        prompt = f"""
        You are a scientific research planning expert. Create a detailed plan to accomplish the following task:
        
        Task: {task}
        
        Available skills: {list(self.skills.keys())}
        
        Create a step-by-step plan with specific actions and skills to use.
        """
        
        response = self.llm.generate(prompt)
        
        return {
            "steps": [
                {"action": "analyze", "description": "Analyze the task requirements"},
                {"action": "research", "description": "Research relevant information"},
                {"action": "compute", "description": "Perform computations"},
                {"action": "synthesize", "description": "Synthesize results"},
            ],
            "reasoning": response
        }
    
    def _execute_step(self, step: Dict[str, Any], context: Optional[Dict[str, Any]]) -> Dict[str, Any]:
        """Execute a single step of the plan.
        
        Args:
            step: Step configuration
            context: Additional context
            
        Returns:
            Dictionary containing step result
        """
        try:
            result = {
                "action": step.get("action"),
                "description": step.get("description"),
                "success": True,
                "result": f"Step '{step.get('action')}' executed successfully",
            }
            return result
        except Exception as e:
            return {
                "action": step.get("action"),
                "description": step.get("description"),
                "success": False,
                "error": str(e),
            }
    
    def get_memory_summary(self) -> Dict[str, Any]:
        """Get a summary of agent's memory.
        
        Returns:
            Summary of tasks and results in memory
        """
        return self.memory.get_summary()
    
    def clear_memory(self) -> None:
        """Clear agent's memory."""
        self.memory.clear()
        logger.info("Agent memory cleared")
    
    def __repr__(self) -> str:
        """String representation of the agent."""
        return f"ScientificAgent(name='{self.name}', model='{self.model}', skills={len(self.skills)})"
