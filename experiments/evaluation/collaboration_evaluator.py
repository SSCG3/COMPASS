"""Collaboration Quality Evaluator - Evaluates multi-agent collaboration effectiveness."""

from typing import Dict, List, Tuple
from dataclasses import dataclass
import numpy as np
from collections import defaultdict

@dataclass
class CollaborationMetrics:
    """Metrics for evaluating collaboration quality."""
    decision_consistency: float
    information_efficiency: float
    conflict_resolution_time: float
    knowledge_sharing_rate: float
    role_utilization: Dict[str, float]
    communication_overhead: int
    
class CollaborationEvaluator:
    """Evaluates the quality of multi-agent collaboration."""
    
    def __init__(self):
        self.message_analyzer = MessageAnalyzer()
        self.decision_tracker = DecisionTracker()
        self.conflict_analyzer = ConflictAnalyzer()
        
    def evaluate(self, collaboration_log: Dict) -> CollaborationMetrics:
        """Evaluate collaboration quality from execution logs."""
        
        # Analyze decision consistency
        decision_consistency = self._analyze_decision_consistency(
            collaboration_log["decisions"]
        )
        
        # Calculate information efficiency
        information_efficiency = self._calculate_information_efficiency(
            collaboration_log["messages"]
        )
        
        # Measure conflict resolution
        conflict_resolution_time = self._measure_conflict_resolution(
            collaboration_log["conflicts"]
        )
        
        # Calculate knowledge sharing
        knowledge_sharing_rate = self._calculate_knowledge_sharing(
            collaboration_log["messages"]
        )
        
        # Analyze role utilization
        role_utilization = self._analyze_role_utilization(
            collaboration_log["agents"]
        )
        
        # Count communication overhead
        communication_overhead = len(collaboration_log["messages"])
        
        return CollaborationMetrics(
            decision_consistency=decision_consistency,
            information_efficiency=information_efficiency,
            conflict_resolution_time=conflict_resolution_time,
            knowledge_sharing_rate=knowledge_sharing_rate,
            role_utilization=role_utilization,
            communication_overhead=communication_overhead
        )
        
    def _analyze_decision_consistency(self, decisions: List[Dict]) -> float:
        """Analyze consistency in decision making."""
        if not decisions:
            return 1.0
            
        # Check if decisions align with stated rationale
        consistency_scores = []
        
        for decision in decisions:
            rationale = decision.get("rationale", "")
            outcome = decision.get("outcome", "")
            
            # Simple consistency check
            # In practice, use NLP to verify alignment
            if rationale and outcome:
                # Check if key terms from rationale appear in outcome
                rationale_terms = set(rationale.lower().split())
                outcome_terms = set(outcome.lower().split())
                
                overlap = len(rationale_terms & outcome_terms)
                consistency = overlap / len(rationale_terms) if rationale_terms else 0
                consistency_scores.append(consistency)
                
        return np.mean(consistency_scores) if consistency_scores else 0.0
        
    def _calculate_information_efficiency(self, messages: List[Dict]) -> float:
        """Calculate how efficiently information is communicated."""
        if not messages:
            return 1.0
            
        # Track unique information pieces
        information_pieces = set()
        redundancy_count = 0
        
        for message in messages:
            content = message.get("content", "")
            # Extract information (simplified)
            info = tuple(content.lower().split()[:5])  # First 5 words as signature
            
            if info in information_pieces:
                redundancy_count += 1
            else:
                information_pieces.add(info)
                
        total_messages = len(messages)
        efficiency = 1 - (redundancy_count / total_messages) if total_messages > 0 else 1.0
        
        return efficiency
        
    def _measure_conflict_resolution(self, conflicts: List[Dict]) -> float:
        """Measure average time to resolve conflicts."""
        if not conflicts:
            return 0.0
            
        resolution_times = []
        
        for conflict in conflicts:
            start_time = conflict.get("start_time", 0)
            end_time = conflict.get("end_time", start_time)
            resolution_time = end_time - start_time
            resolution_times.append(resolution_time)
            
        return np.mean(resolution_times)
        
    def _calculate_knowledge_sharing(self, messages: List[Dict]) -> float:
        """Calculate rate of knowledge sharing between agents."""
        if not messages:
            return 0.0
            
        knowledge_shares = 0
        total_messages = len(messages)
        
        for message in messages:
            # Check if message contains knowledge sharing indicators
            content = message.get("content", "").lower()
            if any(indicator in content for indicator in 
                   ["i found", "discovered", "learned", "evidence shows", "data indicates"]):
                knowledge_shares += 1
                
        return knowledge_shares / total_messages if total_messages > 0 else 0.0
        
    def _analyze_role_utilization(self, agents: Dict) -> Dict[str, float]:
        """Analyze how well each role was utilized."""
        utilization = {}
        
        for agent_id, agent_data in agents.items():
            actions = agent_data.get("actions", [])
            expected_actions = agent_data.get("expected_actions", 1)
            
            utilization[agent_id] = len(actions) / expected_actions if expected_actions > 0 else 0
            
        return utilization

class MessageAnalyzer:
    """Analyzes communication patterns between agents."""
    
    def analyze_patterns(self, messages: List[Dict]) -> Dict:
        """Analyze communication patterns."""
        patterns = {
            "request_response_pairs": 0,
            "broadcast_messages": 0,
            "direct_messages": 0,
            "average_response_time": 0.0
        }
        
        # Track request-response pairs
        pending_requests = {}
        response_times = []
        
        for message in messages:
            msg_type = message.get("type", "")
            sender = message.get("sender", "")
            recipient = message.get("recipient", "")
            timestamp = message.get("timestamp", 0)
            
            if msg_type == "request":
                pending_requests[sender] = timestamp
            elif msg_type == "response" and recipient in pending_requests:
                response_time = timestamp - pending_requests[recipient]
                response_times.append(response_time)
                patterns["request_response_pairs"] += 1
                del pending_requests[recipient]
                
            if recipient == "all":
                patterns["broadcast_messages"] += 1
            else:
                patterns["direct_messages"] += 1
                
        if response_times:
            patterns["average_response_time"] = np.mean(response_times)
            
        return patterns

class DecisionTracker:
    """Tracks and analyzes decision-making processes."""
    
    def track_decisions(self, decision_log: List[Dict]) -> Dict:
        """Track decision-making metrics."""
        metrics = {
            "total_decisions": len(decision_log),
            "consensus_decisions": 0,
            "overruled_decisions": 0,
            "average_participants": 0.0
        }
        
        participant_counts = []
        
        for decision in decision_log:
            participants = decision.get("participants", [])
            participant_counts.append(len(participants))
            
            if decision.get("unanimous", False):
                metrics["consensus_decisions"] += 1
                
            if decision.get("overruled", False):
                metrics["overruled_decisions"] += 1
                
        if participant_counts:
            metrics["average_participants"] = np.mean(participant_counts)
            
        return metrics

class ConflictAnalyzer:
    """Analyzes and categorizes conflicts in collaboration."""
    
    def analyze_conflicts(self, conflicts: List[Dict]) -> Dict:
        """Analyze conflict patterns and resolution strategies."""
        analysis = {
            "total_conflicts": len(conflicts),
            "conflict_types": defaultdict(int),
            "resolution_strategies": defaultdict(int),
            "escalation_rate": 0.0
        }
        
        escalated_count = 0
        
        for conflict in conflicts:
            # Categorize conflict type
            conflict_type = conflict.get("type", "unknown")
            analysis["conflict_types"][conflict_type] += 1
            
            # Track resolution strategy
            resolution = conflict.get("resolution_strategy", "unknown")
            analysis["resolution_strategies"][resolution] += 1
            
            # Check if escalated
            if conflict.get("escalated", False):
                escalated_count += 1
                
        if conflicts:
            analysis["escalation_rate"] = escalated_count / len(conflicts)
            
        return analysis