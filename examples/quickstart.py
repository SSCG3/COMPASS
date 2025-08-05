"""Quick start example for COMPASS framework."""

from compass import COMPASS
from compass.tasks import SoftwareTask


def main():
    """Simple example of using COMPASS to build a TODO application."""
    
    # Initialize COMPASS
    compass = COMPASS(
        llm_provider="openai",
        api_key="your-api-key-here"  # Replace with actual API key
    )
    
    # Define a simple task
    task = SoftwareTask(
        name="todo_app",
        description="Build a REST API for a todo list application",
        requirements=[
            "User authentication with JWT tokens",
            "CRUD operations for todo items",
            "User-specific todo lists",
            "Due date reminders",
            "Priority levels for todos",
            "Search and filter functionality"
        ],
        constraints={
            "technology_stack": ["Python", "FastAPI", "PostgreSQL"],
            "response_time": "<200ms",
            "concurrent_users": 100
        }
    )
    
    print("Starting COMPASS development process...")
    print(f"Task: {task.name}")
    print(f"Requirements: {len(task.requirements)} items")
    
    # Run COMPASS
    result = compass.run(task)
    
    # Display results
    print("\n=== Development Complete ===")
    print(f"Generated {len(result.code)} code files")
    print(f"Generated {len(result.tests)} test files")
    print(f"Test coverage: {result.metrics['test_coverage']*100:.1f}%")
    print(f"Pass rate: {result.metrics['pass_rate']*100:.1f}%")
    print(f"Architecture score: {result.metrics['architecture_score']}/5.0")
    print(f"Development time: {result.metrics['total_duration']:.1f} hours")
    
    # Show key architectural decisions
    print("\n=== Key Decisions ===")
    for decision, details in result.decisions.items():
        print(f"\n{decision}:")
        print(f"  Choice: {details['choice']}")
        print(f"  Confidence: {details['confidence']:.2f}")
    
    # Save generated code
    print("\n=== Saving Generated Code ===")
    for filename, content in result.code.items():
        filepath = f"output/{filename}"
        print(f"Saving {filepath}")
        # In practice, would actually save the files
        # with open(filepath, 'w') as f:
        #     f.write(content)
    
    print("\nDevelopment complete! Check the output directory for generated code.")


if __name__ == "__main__":
    main()