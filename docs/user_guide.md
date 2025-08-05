# COMPASS User Guide

## Getting Started

### Installation

Install COMPASS using pip:

```bash
pip install compass-framework
```

Or install from source:

```bash
git clone https://github.com/[your-username]/COMPASS.git
cd COMPASS
pip install -e .
```

### Basic Usage

```python
from compass import COMPASS
from compass.tasks import SoftwareTask

# Initialize COMPASS
compass = COMPASS(
    llm_provider="openai",
    api_key="your-api-key"
)

# Define a task
task = SoftwareTask(
    name="todo_app",
    description="Build a REST API for a todo list application",
    requirements=[
        "User authentication",
        "CRUD operations for todos",
        "User-specific todo lists",
        "Due date reminders"
    ]
)

# Run COMPASS
result = compass.run(task)

# Access results
print(f"Generated {len(result.code)} code files")
print(f"Test coverage: {result.metrics['test_coverage']*100:.1f}%")
```

## Advanced Configuration

### Custom Quality Thresholds

```python
compass = COMPASS(
    llm_provider="openai",
    api_key="your-api-key",
    config={
        "quality_thresholds": {
            "test_coverage": 0.90,  # Require 90% test coverage
            "max_complexity": 8,    # Maximum cyclomatic complexity
            "max_duplication": 0.03 # Maximum 3% code duplication
        }
    }
)
```

### Collaboration Preferences

```python
config = {
    "collaboration_preferences": {
        "debate_criticality_threshold": 0.6,  # Trigger debates more often
        "max_debate_rounds": 5,               # Allow longer debates
        "consensus_threshold": 0.8            # Require stronger consensus
    }
}
```

## Task Definition

### Simple Task

```python
task = SoftwareTask(
    description="Create a calculator application",
    requirements=["Basic arithmetic operations", "GUI interface"]
)
```

### Complex Task with Constraints

```python
task = SoftwareTask(
    name="enterprise_system",
    description="Build an enterprise resource planning system",
    requirements=[
        "Multi-tenant architecture",
        "Role-based access control",
        "Real-time reporting",
        "Integration with external systems"
    ],
    constraints={
        "technology_stack": ["Python", "PostgreSQL", "Redis"],
        "performance": {
            "response_time_ms": 100,
            "concurrent_users": 1000
        },
        "security": ["OAuth2", "encryption_at_rest"]
    },
    deliverables=[
        "Source code",
        "API documentation",
        "Deployment guide",
        "Security audit report"
    ]
)
```

## Working with Results

### Accessing Generated Code

```python
result = compass.run(task)

# Save generated code
for filename, content in result.code.items():
    with open(f"output/{filename}", "w") as f:
        f.write(content)
```

### Reviewing Decisions

```python
# See what architectural decisions were made
for decision, details in result.decisions.items():
    print(f"\n{decision}:")
    print(f"  Choice: {details['choice']}")
    print(f"  Rationale: {details['rationale']}")
    print(f"  Confidence: {details['confidence']:.2f}")
```

### Quality Metrics

```python
metrics = result.metrics

print(f"Pass Rate: {metrics['pass_rate']*100:.1f}%")
print(f"Test Coverage: {metrics['test_coverage']*100:.1f}%")
print(f"Average Complexity: {metrics['avg_complexity']:.1f}")
print(f"Development Time: {metrics['total_duration']:.1f} hours")
print(f"Debate Time Ratio: {metrics['debate_time_ratio']*100:.1f}%")
```

## Best Practices

### 1. Clear Requirements

Provide specific, measurable requirements:

```python
# Good
requirements = [
    "Response time < 100ms for 95% of requests",
    "Support 1000 concurrent users",
    "99.9% uptime SLA"
]

# Avoid
requirements = [
    "Fast performance",
    "Scalable",
    "Reliable"
]
```

### 2. Appropriate Constraints

Use constraints to guide technology choices:

```python
constraints = {
    "technology_preferences": ["Python", "FastAPI"],
    "deployment": "Kubernetes",
    "database": "PostgreSQL"
}
```

### 3. Monitor Progress

For long-running tasks, use callbacks:

```python
def progress_callback(phase, progress):
    print(f"{phase}: {progress*100:.0f}% complete")

result = compass.run(task, progress_callback=progress_callback)
```

## Troubleshooting

### Common Issues

1. **High token usage**
   - Solution: Reduce debate rounds or increase criticality threshold

2. **Low test coverage**
   - Solution: Lower quality thresholds or provide more specific test requirements

3. **Timeout errors**
   - Solution: Increase timeout or break down complex tasks

### Debug Mode

Enable debug logging:

```python
import logging
logging.basicConfig(level=logging.DEBUG)

compass = COMPASS(
    llm_provider="openai",
    api_key="your-api-key",
    config={"debug": True}
)
```

## Examples

### Web Application

```python
task = SoftwareTask(
    name="blog_platform",
    description="Create a blogging platform with CMS",
    requirements=[
        "User registration and authentication",
        "Rich text editor for posts",
        "Comment system with moderation",
        "SEO-friendly URLs",
        "RSS feed generation"
    ]
)
```

### Game Development

```python
task = SoftwareTask(
    name="multiplayer_game",
    description="Build a real-time multiplayer game",
    requirements=[
        "Support 100 concurrent players",
        "Real-time state synchronization",
        "Anti-cheat mechanisms",
        "Matchmaking system"
    ],
    constraints={
        "latency": "<50ms",
        "tick_rate": 64
    }
)
```

### AI System

```python
task = SoftwareTask(
    name="recommendation_engine",
    description="Build a recommendation system",
    requirements=[
        "Collaborative filtering",
        "Content-based filtering",
        "Real-time recommendations",
        "A/B testing framework"
    ]
)
```