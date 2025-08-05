# COMPASS API Reference

## Core Classes

### COMPASS

Main entry point for the framework.

```python
class COMPASS:
    def __init__(
        self,
        llm_provider: str,
        api_key: str,
        config: Optional[Dict] = None
    )
```

**Parameters:**
- `llm_provider`: LLM provider name ("openai", "anthropic", etc.)
- `api_key`: API key for the LLM provider
- `config`: Optional configuration dictionary

**Methods:**

#### run(task: SoftwareTask) -> Result
Execute a software development task.

**Parameters:**
- `task`: SoftwareTask object defining the requirements

**Returns:**
- `Result`: Object containing code, tests, documentation, and metrics

### SoftwareTask

Defines a software development task.

```python
class SoftwareTask:
    def __init__(
        self,
        name: str,
        description: str,
        requirements: List[str],
        constraints: Optional[Dict] = None,
        deliverables: Optional[List[str]] = None
    )
```

### Agent

Base class for all agents.

```python
class Agent(ABC):
    @abstractmethod
    def propose_solution(self, task: Task) -> Solution
    
    @abstractmethod
    def evaluate_solution(self, solution: Solution) -> Evaluation
    
    @abstractmethod
    def debate(self, topic: Topic, opponents: List[Agent]) -> Argument
    
    @abstractmethod
    def decide_action(self, action_type: str, context: Dict) -> Dict
```

## Core Modules

### task_analyzer

```python
class TaskAnalyzer:
    def analyze(
        self,
        task_description: str,
        requirements: List[str]
    ) -> TaskFeatures
```

### role_allocator

```python
class RoleAllocator:
    def allocate(
        self,
        task_features: TaskFeatures,
        available_agents: List[Agent]
    ) -> Dict[str, Agent]
```

### collaboration_coordinator

```python
class CollaborationCoordinator:
    def coordinate(
        self,
        task_features: TaskFeatures
    ) -> Dict
```

### quality_monitor

```python
class QualityMonitor:
    def evaluate(
        self,
        artifacts: Dict
    ) -> QualityMetrics
    
    def should_trigger_debate(
        self,
        metrics: QualityMetrics
    ) -> bool
```

## Protocols

### DebateProtocol

```python
class DebateProtocol:
    def execute(
        self,
        agents: Dict[str, Agent],
        topic: str,
        context: Dict
    ) -> Dict
```

### RoleProtocol

```python
class RoleProtocol:
    def execute(
        self,
        agents: Dict[str, Agent],
        task_features: TaskFeatures
    ) -> Dict
```

## Data Classes

### TaskFeatures

```python
@dataclass
class TaskFeatures:
    complexity: TaskComplexity
    task_type: TaskType
    estimated_loc: int
    required_roles: List[str]
    critical_decisions: List[str]
```

### QualityMetrics

```python
@dataclass
class QualityMetrics:
    pass_rate: float
    test_coverage: float
    cyclomatic_complexity: float
    code_duplication: float
    architecture_score: float
```

### Result

```python
@dataclass
class Result:
    code: Dict[str, str]
    tests: Dict[str, str]
    documentation: Dict[str, str]
    architecture: Dict
    metrics: Dict
    decisions: Dict
```

## Enums

### TaskComplexity

```python
class TaskComplexity(Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
```

### TaskType

```python
class TaskType(Enum):
    ALGORITHM = "algorithm"
    APPLICATION = "application"
    INTERACTION = "interaction"
```

### CollaborationMode

```python
class CollaborationMode(Enum):
    ROLE_BASED = "role_based"
    DEBATE_BASED = "debate_based"
```

## Configuration

### Quality Thresholds

```python
{
    "quality_thresholds": {
        "test_coverage": 0.85,
        "max_complexity": 10,
        "max_duplication": 0.05,
        "min_architecture_score": 4.0
    }
}
```

### Collaboration Preferences

```python
{
    "collaboration_preferences": {
        "debate_criticality_threshold": 0.7,
        "time_pressure_threshold": 0.8,
        "max_debate_rounds": 3,
        "consensus_threshold": 0.7
    }
}
```

## Error Handling

### CompassException

Base exception for all COMPASS errors.

```python
class CompassException(Exception):
    pass
```

### TaskAnalysisError

Raised when task analysis fails.

```python
class TaskAnalysisError(CompassException):
    pass
```

### CollaborationError

Raised when collaboration process encounters an error.

```python
class CollaborationError(CompassException):
    pass
```