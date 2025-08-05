"""Task definitions for COMPASS framework."""

from typing import List, Dict, Optional
from dataclasses import dataclass, field


@dataclass
class Task:
    """Base class for all tasks."""
    name: str
    description: str
    

@dataclass 
class SoftwareTask(Task):
    """Defines a software development task."""
    requirements: List[str]
    constraints: Optional[Dict] = field(default_factory=dict)
    deliverables: Optional[List[str]] = field(default_factory=list)
    
    def __post_init__(self):
        """Validate task definition."""
        if not self.requirements:
            raise ValueError("Software task must have at least one requirement")
            
        # Set default deliverables if not provided
        if not self.deliverables:
            self.deliverables = [
                "Source code",
                "Unit tests", 
                "Documentation",
                "Architecture design"
            ]