"""Base Agent class for COMPASS framework."""

from abc import ABC, abstractmethod
from typing import Dict, List, Optional, Set, Any
from dataclasses import dataclass
import uuid


@dataclass
class Solution:
    """Represents a solution proposed by an agent."""
    proposal: str
    rationale: str
    evidence: List[str]
    confidence: float
    implementation: Optional[Dict[str, str]] = None
    

@dataclass
class Evaluation:
    """Represents an evaluation of a solution."""
    score: float
    issues: List[str]
    strengths: List[str]
    suggestions: List[str]
    

@dataclass
class Argument:
    """Represents an argument in a debate."""
    position: str
    supporting_points: List[str]
    counter_arguments: Dict[str, str]
    conclusion: str
    

@dataclass
class Topic:
    """Represents a debate topic."""
    name: str
    description: str
    context: Dict[str, Any]
    constraints: List[str]


class Agent(ABC):
    """Abstract base class for all agents in COMPASS."""
    
    def __init__(self, agent_id: Optional[str] = None):
        self.id = agent_id or str(uuid.uuid4())
        self._skills: Set[str] = set()
        self._experience_level: float = 0.5
        self._performance_history: List[float] = []
        self._current_task = None
        self._memory = {}
        
    @abstractmethod
    def propose_solution(self, task: Dict) -> Solution:
        """Generate solution proposal for a given task."""
        pass
        
    @abstractmethod
    def evaluate_solution(self, solution: Solution) -> Evaluation:
        """Evaluate another agent's solution."""
        pass
        
    @abstractmethod
    def debate(self, topic: Topic, opponents: List['Agent']) -> Argument:
        """Participate in structured debate."""
        pass
        
    @abstractmethod
    def decide_action(self, action_type: str, context: Dict) -> Dict:
        """Make decisions based on context."""
        pass
        
    def get_skills(self) -> Set[str]:
        """Get agent's skill set."""
        return self._skills
        
    def get_experience_level(self) -> float:
        """Get agent's experience level (0.0 to 1.0)."""
        return self._experience_level
        
    def get_performance_score(self) -> float:
        """Get agent's average performance score."""
        if not self._performance_history:
            return 0.5
        return sum(self._performance_history) / len(self._performance_history)
        
    def get_availability(self) -> float:
        """Get agent's current availability (0.0 to 1.0)."""
        # Simple implementation - could be enhanced
        return 1.0 if self._current_task is None else 0.3
        
    def update_performance(self, score: float):
        """Update performance history with new score."""
        self._performance_history.append(score)
        # Keep only recent history
        if len(self._performance_history) > 10:
            self._performance_history.pop(0)
            
    def assign_task(self, task: Dict):
        """Assign a task to the agent."""
        self._current_task = task
        
    def complete_task(self):
        """Mark current task as complete."""
        self._current_task = None
        
    def remember(self, key: str, value: Any):
        """Store information in agent's memory."""
        self._memory[key] = value
        
    def recall(self, key: str) -> Optional[Any]:
        """Retrieve information from agent's memory."""
        return self._memory.get(key)
        
    def generate_speech(self, context: Dict, discussion_history: List[Dict]) -> Dict:
        """Generate speech for discussion phase (for game agents)."""
        # Default implementation - override in specific agents
        return {
            "content": "I have no specific observations to share.",
            "accusations": [],
            "defenses": [],
            "claims": []
        }
        
    def generate_response(self, accusations: List[Dict], context: Dict) -> Dict:
        """Generate response to accusations (for game agents)."""
        # Default implementation - override in specific agents
        return {
            "content": "I deny these accusations.",
            "type": "defense"
        }
        
    def decide_vote(self, context: Dict, discussion_log: List[Dict]) -> Dict:
        """Decide who to vote for (for game agents)."""
        # Default implementation - override in specific agents
        alive_players = context.get("alive_players", [])
        if len(alive_players) > 1:
            # Remove self from voting targets
            targets = [p for p in alive_players if p != self.id]
            if targets:
                import random
                return {"target": random.choice(targets)}
        return {"target": None}
        
    def refine_solution(self, feedback: Dict) -> Dict:
        """Refine solution based on feedback."""
        # Default implementation - override in specific agents
        return {
            "position": feedback.get("initial_position", ""),
            "rationale": "Refined based on feedback",
            "evidence": [],
            "confidence": 0.7
        }
        
    def respond_to_critique(self, critique: Dict) -> Dict:
        """Respond to critiques during debate."""
        # Default implementation - override in specific agents
        return {
            "clarification": "I stand by my original position with minor adjustments."
        }