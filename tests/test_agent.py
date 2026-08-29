"""Tests for the Scientific Agent."""

import pytest
from src.core.agent import ScientificAgent
from src.skills.biology import BiologySkills


class TestScientificAgent:
    """Test cases for ScientificAgent."""

    @pytest.fixture
    def agent(self):
        """Create a test agent."""
        return ScientificAgent(
            name="Test Agent",
            model="gpt-4",
            skills=[BiologySkills()]
        )
    
    def test_agent_initialization(self, agent):
        """Test agent initialization."""
        assert agent.name == "Test Agent"
        assert agent.model == "gpt-4"
        assert len(agent.skills) == 1
    
    def test_skill_registration(self, agent):
        """Test skill registration."""
        initial_count = len(agent.skills)
        from src.skills.chemistry import ChemistrySkills
        agent.register_skill(ChemistrySkills())
        assert len(agent.skills) == initial_count + 1
    
    def test_task_execution(self, agent):
        """Test basic task execution."""
        result = agent.run("Test task")
        assert result["status"] in ["completed", "failed"]
        assert "task_id" in result
    
    def test_memory_summary(self, agent):
        """Test memory summary."""
        agent.run("Test task 1")
        agent.run("Test task 2")
        summary = agent.get_memory_summary()
        assert summary["total_tasks"] == 2
