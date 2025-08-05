"""Role Allocator - Performs initial role allocation based on task characteristics."""

from typing import Dict, List, Optional, Set
from dataclasses import dataclass
import random

from .task_analyzer import TaskFeatures, TaskComplexity, TaskType
from ..agents.base_agent import Agent


@dataclass
class AgentCapability:
    """Represents an agent's capabilities for role matching."""
    agent_id: str
    primary_skills: Set[str]
    experience_level: float  # 0.0 to 1.0
    past_performance: float  # 0.0 to 1.0
    availability: float  # 0.0 to 1.0


class RoleAllocator:
    """Allocates agents to roles based on task requirements and agent capabilities."""
    
    def __init__(self):
        # Define role requirements
        self.role_requirements = {
            "product_manager": {
                "skills": {"requirements_analysis", "communication", "planning"},
                "min_experience": 0.6
            },
            "architect": {
                "skills": {"system_design", "architecture", "technology_evaluation"},
                "min_experience": 0.7
            },
            "developer": {
                "skills": {"coding", "debugging", "testing"},
                "min_experience": 0.5
            },
            "tester": {
                "skills": {"testing", "quality_assurance", "automation"},
                "min_experience": 0.5
            },
            "reviewer": {
                "skills": {"code_review", "best_practices", "mentoring"},
                "min_experience": 0.7
            },
            "ui_designer": {
                "skills": {"ui_design", "ux", "frontend"},
                "min_experience": 0.6
            },
            "security_expert": {
                "skills": {"security", "encryption", "vulnerability_analysis"},
                "min_experience": 0.8
            },
            "performance_engineer": {
                "skills": {"performance", "optimization", "profiling"},
                "min_experience": 0.7
            }
        }
        
    def allocate(self, 
                 task_features: TaskFeatures,
                 available_agents: List[Agent]) -> Dict[str, Agent]:
        """Perform initial role allocation."""
        
        # Get agent capabilities
        agent_capabilities = self._assess_agent_capabilities(available_agents)
        
        # Determine required roles from task features
        required_roles = task_features.required_roles
        
        # Perform allocation
        allocation = self._optimal_allocation(
            required_roles,
            agent_capabilities,
            task_features
        )
        
        return allocation
        
    def _assess_agent_capabilities(self, agents: List[Agent]) -> List[AgentCapability]:
        """Assess capabilities of available agents."""
        capabilities = []
        
        for agent in agents:
            # In practice, this would query agent's actual capabilities
            # For now, we'll simulate based on agent properties
            capability = AgentCapability(
                agent_id=agent.id,
                primary_skills=agent.get_skills(),
                experience_level=agent.get_experience_level(),
                past_performance=agent.get_performance_score(),
                availability=agent.get_availability()
            )
            capabilities.append(capability)
            
        return capabilities
        
    def _optimal_allocation(self,
                          required_roles: List[str],
                          agent_capabilities: List[AgentCapability],
                          task_features: TaskFeatures) -> Dict[str, Agent]:
        """Find optimal agent-to-role allocation."""
        
        allocation = {}
        allocated_agents = set()
        
        # Sort roles by importance/difficulty
        sorted_roles = self._sort_roles_by_priority(required_roles, task_features)
        
        for role in sorted_roles:
            # Find best available agent for this role
            best_agent = self._find_best_agent_for_role(
                role,
                agent_capabilities,
                allocated_agents,
                task_features
            )
            
            if best_agent:
                allocation[role] = best_agent
                allocated_agents.add(best_agent.agent_id)
                
        return allocation
        
    def _sort_roles_by_priority(self, 
                               roles: List[str],
                               task_features: TaskFeatures) -> List[str]:
        """Sort roles by priority based on task characteristics."""
        
        # Define base priorities
        role_priorities = {
            "architect": 9,
            "security_expert": 8,
            "product_manager": 7,
            "performance_engineer": 6,
            "developer": 5,
            "reviewer": 4,
            "tester": 3,
            "ui_designer": 2
        }
        
        # Adjust priorities based on task type
        if task_features.task_type == TaskType.INTERACTION:
            role_priorities["ui_designer"] = 7
            
        if task_features.complexity == TaskComplexity.HIGH:
            role_priorities["security_expert"] = 9
            role_priorities["performance_engineer"] = 8
            
        # Sort roles by adjusted priority
        return sorted(roles, key=lambda r: role_priorities.get(r, 0), reverse=True)
        
    def _find_best_agent_for_role(self,
                                 role: str,
                                 agent_capabilities: List[AgentCapability],
                                 allocated_agents: Set[str],
                                 task_features: TaskFeatures) -> Optional[Agent]:
        """Find the best available agent for a specific role."""
        
        role_req = self.role_requirements.get(role, {})
        required_skills = role_req.get("skills", set())
        min_experience = role_req.get("min_experience", 0.5)
        
        # Calculate fitness scores for all available agents
        fitness_scores = []
        
        for capability in agent_capabilities:
            # Skip already allocated agents
            if capability.agent_id in allocated_agents:
                continue
                
            # Calculate skill match
            skill_match = len(capability.primary_skills & required_skills) / len(required_skills) if required_skills else 0
            
            # Check experience threshold
            if capability.experience_level < min_experience:
                continue
                
            # Calculate overall fitness score
            fitness = (
                0.4 * skill_match +
                0.3 * capability.experience_level +
                0.2 * capability.past_performance +
                0.1 * capability.availability
            )
            
            # Adjust fitness based on task complexity
            if task_features.complexity == TaskComplexity.HIGH:
                # Prefer more experienced agents for complex tasks
                fitness *= (1 + 0.2 * capability.experience_level)
                
            fitness_scores.append((capability, fitness))
            
        # Select agent with highest fitness
        if fitness_scores:
            fitness_scores.sort(key=lambda x: x[1], reverse=True)
            best_capability = fitness_scores[0][0]
            
            # Return the actual agent object
            # In practice, this would map capability back to agent
            return self._get_agent_by_id(best_capability.agent_id)
            
        return None
        
    def _get_agent_by_id(self, agent_id: str) -> Agent:
        """Get agent object by ID."""
        # This is a placeholder - in practice, would maintain agent registry
        # For now, return a mock agent
        from ..agents.base_agent import Agent
        return Agent(agent_id)
        
    def reallocate(self,
                  current_allocation: Dict[str, Agent],
                  performance_metrics: Dict[str, float],
                  task_features: TaskFeatures) -> Dict[str, Agent]:
        """Reallocate roles based on performance feedback."""
        
        # Identify underperforming agents
        underperformers = {
            role: agent for role, agent in current_allocation.items()
            if performance_metrics.get(agent.id, 1.0) < 0.6
        }
        
        if not underperformers:
            return current_allocation
            
        # Try to swap with better performing agents
        new_allocation = current_allocation.copy()
        
        for poor_role, poor_agent in underperformers.items():
            # Find a high performer who might be better suited
            for good_role, good_agent in current_allocation.items():
                if good_role == poor_role:
                    continue
                    
                good_performance = performance_metrics.get(good_agent.id, 0.5)
                
                # Check if swap would be beneficial
                if good_performance > 0.8:
                    # Simulate checking if good agent has skills for poor role
                    if self._can_perform_role(good_agent, poor_role):
                        # Swap agents
                        new_allocation[poor_role] = good_agent
                        new_allocation[good_role] = poor_agent
                        break
                        
        return new_allocation
        
    def _can_perform_role(self, agent: Agent, role: str) -> bool:
        """Check if an agent can perform a specific role."""
        role_req = self.role_requirements.get(role, {})
        required_skills = role_req.get("skills", set())
        
        agent_skills = agent.get_skills()
        skill_match = len(agent_skills & required_skills) / len(required_skills) if required_skills else 0
        
        return skill_match > 0.5