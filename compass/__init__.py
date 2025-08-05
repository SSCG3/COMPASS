"""COMPASS: COllaborative Multi-agent Programming with Adaptive roLe-based and debAte-based SynergyS"""

from .compass import COMPASS
from .tasks import SoftwareTask, Task
from .agents.base_agent import Agent
from .core.task_analyzer import TaskAnalyzer, TaskFeatures, TaskComplexity, TaskType
from .core.quality_monitor import QualityMonitor, QualityMetrics
from .exceptions import CompassException, TaskAnalysisError, CollaborationError

__version__ = "0.1.0"
__author__ = "COMPASS Framework Contributors"

__all__ = [
    "COMPASS",
    "SoftwareTask",
    "Task",
    "Agent",
    "TaskAnalyzer",
    "TaskFeatures",
    "TaskComplexity",
    "TaskType",
    "QualityMonitor",
    "QualityMetrics",
    "CompassException",
    "TaskAnalysisError",
    "CollaborationError",
]