"""Debate Protocol - Implements structured debate mechanism for critical decisions."""

import time
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass
from collections import defaultdict
import numpy as np

@dataclass
class Argument:
    """Represents an argument in the debate."""
    agent_id: str
    position: str
    rationale: str
    evidence: List[str]
    confidence: float
    
@dataclass
class DebateRound:
    """Represents one round of debate."""
    arguments: List[Argument]
    rebuttals: Dict[str, List[str]]
    clarifications: Dict[str, str]
    
class DebateProtocol:
    """Implements the structured debate protocol for multi-agent collaboration."""
    
    def __init__(self,
                 max_rounds: int = 3,
                 time_limit_per_round: int = 120,
                 consensus_threshold: float = 0.7):
        self.max_rounds = max_rounds
        self.time_limit_per_round = time_limit_per_round
        self.consensus_threshold = consensus_threshold
        
    def execute(self, 
                agents: Dict[str, 'Agent'],
                topic: str,
                context: Dict) -> Dict:
        """Execute structured debate protocol."""
        
        debate_state = {
            "topic": topic,
            "context": context,
            "rounds": [],
            "consensus": None,
            "role_adjustments": []
        }
        
        # Phase 1: Initial position generation
        initial_positions = self._generate_initial_positions(agents, topic, context)
        
        # Phase 2: Iterative debate rounds
        for round_num in range(self.max_rounds):
            round_start = time.time()
            
            debate_round = self._conduct_debate_round(
                agents,
                initial_positions,
                debate_state["rounds"]
            )
            
            debate_state["rounds"].append(debate_round)
            
            # Check for consensus
            consensus_check = self._check_consensus(debate_round)
            if consensus_check["reached"]:
                debate_state["consensus"] = consensus_check["decision"]
                break
                
            # Time limit check
            if time.time() - round_start > self.time_limit_per_round:
                break
                
        # Phase 3: Final decision and synthesis
        if not debate_state["consensus"]:
            debate_state["consensus"] = self._synthesize_decision(debate_state["rounds"])
            
        # Phase 4: Evaluate performance and suggest role adjustments
        debate_state["role_adjustments"] = self._evaluate_debate_performance(
            agents,
            debate_state
        )
        
        return debate_state
        
    def _generate_initial_positions(self, 
                                   agents: Dict[str, 'Agent'],
                                   topic: str,
                                   context: Dict) -> Dict[str, Argument]:
        """Each agent generates their initial position on the topic."""
        positions = {}
        
        for agent_id, agent in agents.items():
            # Agent generates solution/position
            solution = agent.propose_solution({
                "topic": topic,
                "context": context,
                "role": agent_id
            })
            
            positions[agent_id] = Argument(
                agent_id=agent_id,
                position=solution.proposal,
                rationale=solution.rationale,
                evidence=solution.evidence,
                confidence=solution.confidence
            )
            
        return positions
        
    def _conduct_debate_round(self,
                             agents: Dict[str, 'Agent'],
                             initial_positions: Dict[str, Argument],
                             previous_rounds: List[DebateRound]) -> DebateRound:
        """Conduct one round of structured debate."""
        
        round_arguments = []
        rebuttals = defaultdict(list)
        clarifications = {}
        
        # Step 1: Present arguments (considering previous rounds)
        for agent_id, agent in agents.items():
            argument = self._refine_argument(
                agent,
                initial_positions[agent_id],
                previous_rounds
            )
            round_arguments.append(argument)
            
        # Step 2: Cross-examination and rebuttals
        for agent_id, agent in agents.items():
            other_arguments = [arg for arg in round_arguments if arg.agent_id != agent_id]
            
            for other_arg in other_arguments:
                critique = agent.evaluate_solution({
                    "proposal": other_arg.position,
                    "rationale": other_arg.rationale,
                    "evidence": other_arg.evidence
                })
                
                if critique.issues:
                    rebuttals[other_arg.agent_id].extend(critique.issues)
                    
        # Step 3: Clarifications and responses
        for agent_id, agent in agents.items():
            if agent_id in rebuttals:
                response = agent.respond_to_critique({
                    "critiques": rebuttals[agent_id],
                    "original_position": initial_positions[agent_id].position
                })
                clarifications[agent_id] = response["clarification"]
                
        return DebateRound(
            arguments=round_arguments,
            rebuttals=dict(rebuttals),
            clarifications=clarifications
        )
        
    def _refine_argument(self,
                        agent: 'Agent',
                        initial_position: Argument,
                        previous_rounds: List[DebateRound]) -> Argument:
        """Refine argument based on previous debate rounds."""
        
        # Collect feedback from previous rounds
        feedback = []
        for round in previous_rounds:
            if initial_position.agent_id in round.rebuttals:
                feedback.extend(round.rebuttals[initial_position.agent_id])
                
        # Agent refines their position
        refined = agent.refine_solution({
            "initial_position": initial_position.position,
            "feedback": feedback,
            "other_solutions": [arg.position for round in previous_rounds 
                              for arg in round.arguments]
        })
        
        return Argument(
            agent_id=initial_position.agent_id,
            position=refined["position"],
            rationale=refined["rationale"],
            evidence=refined.get("evidence", initial_position.evidence),
            confidence=refined.get("confidence", initial_position.confidence)
        )
        
    def _check_consensus(self, debate_round: DebateRound) -> Dict:
        """Check if consensus has been reached."""
        
        # Extract all positions
        positions = [arg.position for arg in debate_round.arguments]
        
        # Simple similarity check (can be enhanced with embeddings)
        similarity_matrix = self._calculate_position_similarity(positions)
        
        # Check if all positions are sufficiently similar
        avg_similarity = np.mean(similarity_matrix[np.triu_indices_from(similarity_matrix, 1)])
        
        if avg_similarity > self.consensus_threshold:
            # Synthesize consensus position
            consensus_position = self._merge_similar_positions(debate_round.arguments)
            return {
                "reached": True,
                "decision": consensus_position,
                "confidence": avg_similarity
            }
            
        return {"reached": False}
        
    def _calculate_position_similarity(self, positions: List[str]) -> np.ndarray:
        """Calculate pairwise similarity between positions."""
        n = len(positions)
        similarity_matrix = np.eye(n)
        
        # Simplified similarity calculation (should use embeddings in practice)
        for i in range(n):
            for j in range(i+1, n):
                # Count common keywords as a simple similarity metric
                words_i = set(positions[i].lower().split())
                words_j = set(positions[j].lower().split())
                
                intersection = len(words_i & words_j)
                union = len(words_i | words_j)
                
                similarity = intersection / union if union > 0 else 0
                similarity_matrix[i, j] = similarity
                similarity_matrix[j, i] = similarity
                
        return similarity_matrix
        
    def _merge_similar_positions(self, arguments: List[Argument]) -> Dict:
        """Merge similar positions into a consensus."""
        
        # Weight positions by confidence
        total_confidence = sum(arg.confidence for arg in arguments)
        
        # Extract common elements
        common_elements = []
        all_evidence = []
        
        for arg in arguments:
            # In practice, use NLP to extract key points
            common_elements.append(arg.position)
            all_evidence.extend(arg.evidence)
            
        # Create consensus (simplified - should use LLM for synthesis)
        consensus = {
            "decision": f"Consensus: {arguments[0].position}",  # Placeholder
            "rationale": "Synthesized from multiple viewpoints",
            "evidence": list(set(all_evidence)),
            "confidence": total_confidence / len(arguments)
        }
        
        return consensus
        
    def _synthesize_decision(self, debate_rounds: List[DebateRound]) -> Dict:
        """Synthesize final decision when consensus not reached."""
        
        # Collect all arguments
        all_arguments = []
        for round in debate_rounds:
            all_arguments.extend(round.arguments)
            
        # Weight by confidence and rebuttals
        scores = {}
        for arg in all_arguments:
            # Penalize heavily rebutted arguments
            rebuttal_count = sum(1 for round in debate_rounds 
                               if arg.agent_id in round.rebuttals)
            
            score = arg.confidence * (1 - 0.1 * rebuttal_count)
            scores[arg.agent_id] = scores.get(arg.agent_id, 0) + score
            
        # Select best position
        best_agent = max(scores, key=scores.get)
        best_argument = next(arg for arg in all_arguments if arg.agent_id == best_agent)
        
        return {
            "decision": best_argument.position,
            "rationale": f"Selected based on debate performance. Score: {scores[best_agent]:.2f}",
            "evidence": best_argument.evidence,
            "confidence": scores[best_agent] / sum(scores.values())
        }
        
    def _evaluate_debate_performance(self, 
                                   agents: Dict[str, 'Agent'],
                                   debate_state: Dict) -> List[Dict]:
        """Evaluate agent performance and suggest role adjustments."""
        
        adjustments = []
        performance_scores = self._calculate_performance_scores(debate_state)
        
        # Identify top and bottom performers
        sorted_agents = sorted(performance_scores.items(), key=lambda x: x[1], reverse=True)
        
        if len(sorted_agents) >= 2:
            top_performer = sorted_agents[0][0]
            bottom_performer = sorted_agents[-1][0]
            
            # Suggest role swap if performance gap is significant
            if sorted_agents[0][1] - sorted_agents[-1][1] > 0.3:
                adjustments.append({
                    "type": "swap",
                    "roles": [top_performer, bottom_performer],
                    "reason": f"Performance gap: {sorted_agents[0][1]:.2f} vs {sorted_agents[-1][1]:.2f}"
                })
                
        return adjustments
        
    def _calculate_performance_scores(self, debate_state: Dict) -> Dict[str, float]:
        """Calculate performance scores for each agent."""
        scores = defaultdict(float)
        
        for round in debate_state["rounds"]:
            for arg in round.arguments:
                # Base score from confidence
                scores[arg.agent_id] += arg.confidence
                
                # Penalty for rebuttals received
                if arg.agent_id in round.rebuttals:
                    scores[arg.agent_id] -= 0.1 * len(round.rebuttals[arg.agent_id])
                    
                # Bonus for providing clarifications
                if arg.agent_id in round.clarifications:
                    scores[arg.agent_id] += 0.05
                    
        # Normalize scores
        total = sum(scores.values())
        if total > 0:
            for agent_id in scores:
                scores[agent_id] /= total
                
        return dict(scores)