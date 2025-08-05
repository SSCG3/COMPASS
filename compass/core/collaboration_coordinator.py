"""Collaboration Coordinator - Manages two-phase collaboration process."""

import time
from typing import Dict, List, Optional, Tuple
from enum import Enum
from dataclasses import dataclass
import numpy as np

from .task_analyzer import TaskFeatures, TaskComplexity
from ..agents.base_agent import Agent
from ..protocols.debate_protocol import DebateProtocol
from ..protocols.role_protocol import RoleProtocol

class CollaborationMode(Enum):
    ROLE_BASED = "role_based"
    DEBATE_BASED = "debate_based"

@dataclass
class CollaborationState:
    """Current state of collaboration."""
    mode: CollaborationMode
    phase: str
    quality_trend: float
    time_elapsed: float
    decisions_made: List[str]
    
class AdaptiveSwitcher:
    """Implements adaptive switching between collaboration modes."""
    
    def __init__(self, 
                 quality_threshold: float = 0.85,
                 criticality_threshold: float = 0.7,
                 time_pressure_threshold: float = 0.8):
        self.quality_threshold = quality_threshold
        self.criticality_threshold = criticality_threshold
        self.time_pressure_threshold = time_pressure_threshold
        
        # Learning parameters (can be optimized via RL)
        self.switching_history = []
        self.performance_history = []
        
    def should_switch(self, 
                     current_state: CollaborationState,
                     decision_criticality: float,
                     time_pressure: float) -> Tuple[bool, CollaborationMode]:
        """Determine if collaboration mode should be switched."""
        
        # Quality-driven switching
        if current_state.quality_trend < self.quality_threshold:
            return True, CollaborationMode.DEBATE_BASED
            
        # Criticality-driven switching  
        if decision_criticality > self.criticality_threshold:
            return True, CollaborationMode.DEBATE_BASED
            
        # Time-pressure switching
        if time_pressure > self.time_pressure_threshold:
            return True, CollaborationMode.ROLE_BASED
            
        # Default: maintain current mode
        return False, current_state.mode
        
    def update_history(self, switch_decision: bool, performance_gain: float):
        """Update switching history for learning."""
        self.switching_history.append(switch_decision)
        self.performance_history.append(performance_gain)
        
        # Simple online learning (can be enhanced)
        if len(self.performance_history) > 10:
            avg_gain_with_switch = np.mean([p for i, p in enumerate(self.performance_history) 
                                           if self.switching_history[i]])
            avg_gain_without_switch = np.mean([p for i, p in enumerate(self.performance_history) 
                                              if not self.switching_history[i]])
            
            # Adjust thresholds based on performance
            if avg_gain_with_switch > avg_gain_without_switch:
                self.criticality_threshold *= 0.95  # Switch more often
            else:
                self.criticality_threshold *= 1.05  # Switch less often

class CollaborationCoordinator:
    """Coordinates the two-phase collaboration process."""
    
    def __init__(self, agents: Dict[str, Agent]):
        self.agents = agents
        self.role_protocol = RoleProtocol()
        self.debate_protocol = DebateProtocol()
        self.adaptive_switcher = AdaptiveSwitcher()
        
        self.state = CollaborationState(
            mode=CollaborationMode.ROLE_BASED,
            phase="initialization",
            quality_trend=1.0,
            time_elapsed=0.0,
            decisions_made=[]
        )
        
    def coordinate(self, task_features: TaskFeatures) -> Dict:
        """Main coordination loop for two-phase collaboration."""
        results = {
            "phases": [],
            "decisions": {},
            "artifacts": {},
            "metrics": {}
        }
        
        start_time = time.time()
        
        # Phase 1: Initial role-based development
        self.state.phase = "initial_development"
        self.state.mode = CollaborationMode.ROLE_BASED
        
        role_results = self._execute_role_based_phase(task_features)
        results["phases"].append({
            "phase": "initial_development",
            "mode": "role_based",
            "duration": time.time() - start_time,
            "output": role_results
        })
        
        # Identify critical decision points
        critical_decisions = self._identify_critical_decisions(
            task_features.critical_decisions,
            role_results
        )
        
        # Phase 2: Debate-based optimization at critical points
        for decision_point in critical_decisions:
            self.state.phase = f"optimize_{decision_point}"
            
            # Check if we should switch to debate mode
            decision_criticality = self._evaluate_criticality(decision_point)
            time_pressure = self._calculate_time_pressure(start_time, task_features)
            
            should_switch, new_mode = self.adaptive_switcher.should_switch(
                self.state,
                decision_criticality,
                time_pressure
            )
            
            if should_switch and new_mode == CollaborationMode.DEBATE_BASED:
                debate_start = time.time()
                
                debate_results = self._execute_debate_phase(
                    decision_point,
                    role_results
                )
                
                results["phases"].append({
                    "phase": f"debate_{decision_point}",
                    "mode": "debate_based",
                    "duration": time.time() - debate_start,
                    "output": debate_results
                })
                
                results["decisions"][decision_point] = debate_results["consensus"]
                
                # Update role assignments if needed
                if debate_results.get("role_adjustments"):
                    self._adjust_roles(debate_results["role_adjustments"])
                    
        # Final integration phase
        self.state.phase = "integration"
        integration_results = self._integrate_results(results)
        
        results["artifacts"] = integration_results["artifacts"]
        results["metrics"] = self._calculate_metrics(results)
        
        return results
        
    def _execute_role_based_phase(self, task_features: TaskFeatures) -> Dict:
        """Execute role-based collaboration phase."""
        return self.role_protocol.execute(
            agents=self.agents,
            task_features=task_features
        )
        
    def _execute_debate_phase(self, decision_point: str, context: Dict) -> Dict:
        """Execute debate-based collaboration phase."""
        # Select relevant agents for debate
        debate_agents = self._select_debate_participants(decision_point)
        
        return self.debate_protocol.execute(
            agents=debate_agents,
            topic=decision_point,
            context=context
        )
        
    def _identify_critical_decisions(self, 
                                   predefined_decisions: List[str],
                                   role_results: Dict) -> List[str]:
        """Identify critical decision points from role-based phase."""
        critical_decisions = predefined_decisions.copy()
        
        # Add decisions based on quality indicators
        if role_results.get("quality_concerns"):
            for concern in role_results["quality_concerns"]:
                if concern["severity"] > 0.7:
                    critical_decisions.append(concern["decision_point"])
                    
        return list(set(critical_decisions))  # Remove duplicates
        
    def _evaluate_criticality(self, decision_point: str) -> float:
        """Evaluate the criticality of a decision point."""
        criticality_scores = {
            "architecture_design": 0.9,
            "technology_selection": 0.8,
            "algorithm_selection": 0.85,
            "security_strategy": 0.95,
            "performance_optimization": 0.75,
            "api_design": 0.7,
            "data_model": 0.8
        }
        
        return criticality_scores.get(decision_point, 0.5)
        
    def _calculate_time_pressure(self, start_time: float, task_features: TaskFeatures) -> float:
        """Calculate current time pressure."""
        elapsed = time.time() - start_time
        
        # Estimate expected time based on task complexity
        expected_times = {
            TaskComplexity.LOW: 3600,    # 1 hour
            TaskComplexity.MEDIUM: 10800, # 3 hours  
            TaskComplexity.HIGH: 21600    # 6 hours
        }
        
        expected_time = expected_times[task_features.complexity]
        
        return min(elapsed / expected_time, 1.0)
        
    def _select_debate_participants(self, decision_point: str) -> Dict[str, Agent]:
        """Select appropriate agents for debate based on decision type."""
        participant_mapping = {
            "architecture_design": ["architect", "developer", "reviewer"],
            "technology_selection": ["architect", "developer", "product_manager"],
            "algorithm_selection": ["developer", "reviewer", "performance_engineer"],
            "security_strategy": ["security_expert", "architect", "developer"],
            "performance_optimization": ["performance_engineer", "developer", "architect"]
        }
        
        participants = participant_mapping.get(decision_point, ["architect", "developer"])
        
        return {role: agent for role, agent in self.agents.items() 
                if role in participants}
        
    def _adjust_roles(self, adjustments: List[Dict]):
        """Dynamically adjust role assignments based on debate outcomes."""
        for adjustment in adjustments:
            if adjustment["type"] == "swap":
                # Swap roles between two agents
                role1, role2 = adjustment["roles"]
                self.agents[role1], self.agents[role2] = self.agents[role2], self.agents[role1]
                
            elif adjustment["type"] == "merge":
                # Merge two roles into one
                primary_role = adjustment["primary"]
                secondary_role = adjustment["secondary"]
                # Implementation depends on specific agent architecture
                
            elif adjustment["type"] == "split":
                # Split one role into multiple
                # Implementation depends on available agent pool
                pass
                
    def _integrate_results(self, results: Dict) -> Dict:
        """Integrate results from all phases into final artifacts."""
        artifacts = {
            "code": {},
            "documentation": {},
            "tests": {},
            "architecture": {}
        }
        
        # Merge code from different phases
        for phase in results["phases"]:
            if "code" in phase["output"]:
                artifacts["code"].update(phase["output"]["code"])
                
        # Consolidate architectural decisions
        for decision, details in results["decisions"].items():
            artifacts["architecture"][decision] = details
            
        return {"artifacts": artifacts}
        
    def _calculate_metrics(self, results: Dict) -> Dict:
        """Calculate collaboration metrics."""
        metrics = {
            "total_duration": sum(phase["duration"] for phase in results["phases"]),
            "debate_time_ratio": sum(phase["duration"] for phase in results["phases"] 
                                   if "debate" in phase["phase"]) / 
                                sum(phase["duration"] for phase in results["phases"]),
            "decision_count": len(results["decisions"]),
            "mode_switches": self._count_mode_switches(results["phases"])
        }
        
        return metrics
        
    def _count_mode_switches(self, phases: List[Dict]) -> int:
        """Count the number of collaboration mode switches."""
        if len(phases) < 2:
            return 0
            
        switches = 0
        for i in range(1, len(phases)):
            if phases[i]["mode"] != phases[i-1]["mode"]:
                switches += 1
                
        return switches