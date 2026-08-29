"""Basic usage example of the Scientific Agent."""

from src.core.agent import ScientificAgent
from src.skills.biology import BiologySkills
from src.skills.chemistry import ChemistrySkills


def main():
    """Run basic example."""
    
    # Initialize agent with skills
    agent = ScientificAgent(
        name="Research Assistant",
        model="gpt-4",
        skills=[BiologySkills(), ChemistrySkills()],
        max_iterations=5
    )
    
    # Run a simple task
    task = "Analyze the protein structure of hemoglobin and predict its binding properties"
    result = agent.run(task)
    
    print("\n=== Task Result ===")
    print(f"Task ID: {result['task_id']}")
    print(f"Status: {result['status']}")
    print(f"Steps executed: {len(result['steps'])}")
    
    # Display memory summary
    print("\n=== Memory Summary ===")
    summary = agent.get_memory_summary()
    print(f"Total tasks: {summary['total_tasks']}")
    print(f"Total results: {summary['total_results']}")
    

if __name__ == "__main__":
    main()
