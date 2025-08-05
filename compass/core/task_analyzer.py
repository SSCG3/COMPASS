"""Task Analyzer Module - Analyzes input requirements and identifies task characteristics."""

import re
from typing import Dict, List, Tuple
from dataclasses import dataclass
from enum import Enum

class TaskComplexity(Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    
class TaskType(Enum):
    ALGORITHM = "algorithm"
    APPLICATION = "application"
    INTERACTION = "interaction"

@dataclass
class TaskFeatures:
    """Features extracted from task description."""
    complexity: TaskComplexity
    task_type: TaskType
    estimated_loc: int
    required_roles: List[str]
    critical_decisions: List[str]
    
class TaskAnalyzer:
    """Analyzes software development tasks to determine optimal collaboration strategy."""
    
    def __init__(self):
        self.complexity_keywords = {
            TaskComplexity.HIGH: ["distributed", "real-time", "concurrent", "scalable", "secure"],
            TaskComplexity.MEDIUM: ["multi-user", "database", "api", "responsive"],
            TaskComplexity.LOW: ["simple", "basic", "prototype", "demo"]
        }
        
        self.type_patterns = {
            TaskType.ALGORITHM: ["algorithm", "sorting", "search", "optimization", "data structure"],
            TaskType.APPLICATION: ["application", "system", "platform", "service", "backend"],
            TaskType.INTERACTION: ["game", "chat", "real-time", "multiplayer", "interactive"]
        }
        
    def analyze(self, task_description: str, requirements: List[str]) -> TaskFeatures:
        """Analyze task and extract features for collaboration planning."""
        complexity = self._estimate_complexity(task_description, requirements)
        task_type = self._identify_type(task_description)
        estimated_loc = self._estimate_size(complexity, task_type)
        required_roles = self._determine_roles(complexity, task_type)
        critical_decisions = self._identify_critical_decisions(task_description, requirements)
        
        return TaskFeatures(
            complexity=complexity,
            task_type=task_type,
            estimated_loc=estimated_loc,
            required_roles=required_roles,
            critical_decisions=critical_decisions
        )
        
    def _estimate_complexity(self, description: str, requirements: List[str]) -> TaskComplexity:
        """Estimate task complexity based on keywords and requirements."""
        text = description.lower() + " ".join(requirements).lower()
        
        scores = {}
        for level, keywords in self.complexity_keywords.items():
            scores[level] = sum(1 for keyword in keywords if keyword in text)
            
        # Additional complexity factors
        if len(requirements) > 10:
            scores[TaskComplexity.HIGH] += 2
        elif len(requirements) > 5:
            scores[TaskComplexity.MEDIUM] += 1
            
        return max(scores, key=scores.get)
        
    def _identify_type(self, description: str) -> TaskType:
        """Identify the type of task."""
        text = description.lower()
        
        scores = {}
        for task_type, patterns in self.type_patterns.items():
            scores[task_type] = sum(1 for pattern in patterns if pattern in text)
            
        return max(scores, key=scores.get) if max(scores.values()) > 0 else TaskType.APPLICATION
        
    def _estimate_size(self, complexity: TaskComplexity, task_type: TaskType) -> int:
        """Estimate lines of code based on complexity and type."""
        base_sizes = {
            TaskComplexity.LOW: 1000,
            TaskComplexity.MEDIUM: 5000,
            TaskComplexity.HIGH: 15000
        }
        
        type_multipliers = {
            TaskType.ALGORITHM: 0.5,
            TaskType.APPLICATION: 1.0,
            TaskType.INTERACTION: 1.2
        }
        
        return int(base_sizes[complexity] * type_multipliers[task_type])
        
    def _determine_roles(self, complexity: TaskComplexity, task_type: TaskType) -> List[str]:
        """Determine required roles based on task characteristics."""
        base_roles = ["product_manager", "architect", "developer", "tester"]
        
        if complexity in [TaskComplexity.MEDIUM, TaskComplexity.HIGH]:
            base_roles.append("reviewer")
            
        if task_type == TaskType.INTERACTION:
            base_roles.append("ui_designer")
            
        if complexity == TaskComplexity.HIGH:
            base_roles.extend(["security_expert", "performance_engineer"])
            
        return base_roles
        
    def _identify_critical_decisions(self, description: str, requirements: List[str]) -> List[str]:
        """Identify decision points that require debate."""
        critical_decisions = []
        
        # Architecture decisions
        if any(keyword in description.lower() for keyword in ["architecture", "design", "scalable"]):
            critical_decisions.append("architecture_design")
            
        # Technology stack
        if any(keyword in description.lower() for keyword in ["technology", "framework", "stack"]):
            critical_decisions.append("technology_selection")
            
        # Algorithm selection
        if "algorithm" in description.lower():
            critical_decisions.append("algorithm_selection")
            
        # Security considerations
        if any(keyword in description.lower() for keyword in ["secure", "authentication", "encryption"]):
            critical_decisions.append("security_strategy")
            
        # Performance optimization
        if any(keyword in description.lower() for keyword in ["performance", "optimize", "real-time"]):
            critical_decisions.append("performance_optimization")
            
        return critical_decisions