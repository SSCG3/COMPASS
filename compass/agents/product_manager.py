"""Product Manager Agent implementation."""

from typing import Dict, List, Set
from .base_agent import Agent, Solution, Evaluation, Argument, Topic


class ProductManagerAgent(Agent):
    """Product Manager agent responsible for requirements analysis and planning."""
    
    def __init__(self, agent_id: str = "product_manager"):
        super().__init__(agent_id)
        self._skills = {
            "requirements_analysis",
            "communication", 
            "planning",
            "stakeholder_management",
            "prioritization",
            "user_research"
        }
        self._experience_level = 0.7
        
    def propose_solution(self, task: Dict) -> Solution:
        """Generate solution proposal focusing on requirements and user needs."""
        
        # Analyze requirements
        requirements = task.get("requirements", [])
        constraints = task.get("constraints", {})
        
        # Create structured requirements document
        proposal = self._create_requirements_doc(requirements, constraints)
        
        # Identify key user stories
        user_stories = self._extract_user_stories(requirements)
        
        # Define success criteria
        success_criteria = self._define_success_criteria(requirements)
        
        rationale = (
            "Based on the analysis of user needs and business requirements, "
            "I've structured the project into clear user stories with defined "
            "acceptance criteria. This approach ensures we deliver value to users "
            "while meeting technical constraints."
        )
        
        evidence = [
            f"Identified {len(user_stories)} user stories",
            f"Defined {len(success_criteria)} success criteria",
            "Prioritized features based on user value and technical feasibility"
        ]
        
        implementation = {
            "requirements.md": proposal,
            "user_stories.md": self._format_user_stories(user_stories),
            "success_criteria.md": self._format_success_criteria(success_criteria)
        }
        
        return Solution(
            proposal=proposal,
            rationale=rationale,
            evidence=evidence,
            confidence=0.85,
            implementation=implementation
        )
        
    def evaluate_solution(self, solution: Solution) -> Evaluation:
        """Evaluate solution from product perspective."""
        
        issues = []
        strengths = []
        suggestions = []
        
        # Check if solution addresses user needs
        if "user" not in solution.proposal.lower():
            issues.append("Solution doesn't clearly address user needs")
            suggestions.append("Add user-centric features and benefits")
        else:
            strengths.append("Solution considers user perspective")
            
        # Check for measurable outcomes
        if not any(word in solution.proposal.lower() for word in ["metric", "measure", "kpi"]):
            issues.append("Lacks measurable success criteria")
            suggestions.append("Define KPIs and success metrics")
            
        # Check for prioritization
        if "priorit" in solution.proposal.lower():
            strengths.append("Features are prioritized")
        else:
            suggestions.append("Prioritize features based on user value")
            
        score = 0.7
        score += 0.1 * len(strengths)
        score -= 0.1 * len(issues)
        score = max(0.0, min(1.0, score))
        
        return Evaluation(
            score=score,
            issues=issues,
            strengths=strengths,
            suggestions=suggestions
        )
        
    def debate(self, topic: Topic, opponents: List[Agent]) -> Argument:
        """Participate in debate focusing on user value and business needs."""
        
        position = f"We should prioritize {topic.name} based on user needs and business value"
        
        supporting_points = [
            "User research indicates this is a critical pain point",
            "This aligns with our product strategy and roadmap",
            "The ROI analysis shows positive returns within 6 months",
            "Competitor analysis reveals this as a key differentiator"
        ]
        
        counter_arguments = {
            "technical_complexity": "While technically complex, the user value justifies the investment",
            "resource_constraints": "We can phase the implementation to manage resources effectively",
            "timeline_concerns": "An MVP approach allows us to deliver value quickly while iterating"
        }
        
        conclusion = (
            f"Based on user needs analysis and business objectives, {topic.name} "
            "should be implemented with a phased approach that delivers early value "
            "while managing technical and resource constraints."
        )
        
        return Argument(
            position=position,
            supporting_points=supporting_points,
            counter_arguments=counter_arguments,
            conclusion=conclusion
        )
        
    def decide_action(self, action_type: str, context: Dict) -> Dict:
        """Make product decisions based on context."""
        
        if action_type == "feature_prioritization":
            return self._prioritize_features(context)
        elif action_type == "requirement_clarification":
            return self._clarify_requirements(context)
        elif action_type == "scope_decision":
            return self._decide_scope(context)
        else:
            return {"decision": "defer", "reason": "Need more information"}
            
    def _create_requirements_doc(self, requirements: List[str], constraints: Dict) -> str:
        """Create structured requirements document."""
        
        doc = "# Product Requirements Document\n\n"
        doc += "## Overview\n"
        doc += "This document outlines the functional and non-functional requirements.\n\n"
        
        doc += "## Functional Requirements\n"
        for i, req in enumerate(requirements, 1):
            doc += f"{i}. {req}\n"
        doc += "\n"
        
        doc += "## Constraints\n"
        for key, value in constraints.items():
            doc += f"- **{key}**: {value}\n"
        doc += "\n"
        
        doc += "## Acceptance Criteria\n"
        doc += "- All functional requirements implemented and tested\n"
        doc += "- Performance metrics meet specified constraints\n"
        doc += "- User acceptance testing passed\n"
        
        return doc
        
    def _extract_user_stories(self, requirements: List[str]) -> List[Dict]:
        """Extract user stories from requirements."""
        
        user_stories = []
        
        for req in requirements:
            # Simple heuristic - in practice would use NLP
            story = {
                "title": req[:50],
                "description": f"As a user, I want {req.lower()} so that I can achieve my goals",
                "acceptance_criteria": [
                    f"{req} is fully functional",
                    "Feature is intuitive and user-friendly",
                    "Performance meets requirements"
                ],
                "priority": "high" if any(word in req.lower() for word in ["critical", "must", "essential"]) else "medium"
            }
            user_stories.append(story)
            
        return user_stories
        
    def _define_success_criteria(self, requirements: List[str]) -> List[str]:
        """Define measurable success criteria."""
        
        criteria = [
            "All requirements implemented with 95%+ test coverage",
            "User satisfaction score > 4.0/5.0",
            "System performance meets all specified benchmarks",
            "Zero critical security vulnerabilities",
            "Documentation complete and approved"
        ]
        
        # Add specific criteria based on requirements
        if any("real-time" in req.lower() for req in requirements):
            criteria.append("Real-time features respond within 50ms")
            
        if any("scale" in req.lower() for req in requirements):
            criteria.append("System successfully handles specified concurrent users")
            
        return criteria
        
    def _format_user_stories(self, stories: List[Dict]) -> str:
        """Format user stories for documentation."""
        
        doc = "# User Stories\n\n"
        
        for i, story in enumerate(stories, 1):
            doc += f"## Story {i}: {story['title']}\n"
            doc += f"**Priority**: {story['priority']}\n\n"
            doc += f"{story['description']}\n\n"
            doc += "**Acceptance Criteria**:\n"
            for criterion in story['acceptance_criteria']:
                doc += f"- {criterion}\n"
            doc += "\n"
            
        return doc
        
    def _format_success_criteria(self, criteria: List[str]) -> str:
        """Format success criteria for documentation."""
        
        doc = "# Success Criteria\n\n"
        doc += "The project will be considered successful when:\n\n"
        
        for criterion in criteria:
            doc += f"- {criterion}\n"
            
        return doc
        
    def _prioritize_features(self, context: Dict) -> Dict:
        """Prioritize features based on value and effort."""
        
        features = context.get("features", [])
        
        # Simple scoring based on keywords
        scored_features = []
        for feature in features:
            score = 0
            if any(word in feature.lower() for word in ["core", "essential", "critical"]):
                score += 3
            if any(word in feature.lower() for word in ["user", "customer"]):
                score += 2
            if any(word in feature.lower() for word in ["nice", "optional"]):
                score -= 1
                
            scored_features.append((feature, score))
            
        # Sort by score
        scored_features.sort(key=lambda x: x[1], reverse=True)
        
        return {
            "prioritized_features": [f[0] for f in scored_features],
            "rationale": "Prioritized based on user value and business impact"
        }
        
    def _clarify_requirements(self, context: Dict) -> Dict:
        """Clarify ambiguous requirements."""
        
        requirement = context.get("requirement", "")
        
        questions = [
            "Who are the primary users of this feature?",
            "What is the expected usage frequency?",
            "What are the performance requirements?",
            "Are there any security considerations?",
            "What is the success metric for this feature?"
        ]
        
        return {
            "clarification_needed": True,
            "questions": questions,
            "suggestion": "Let's schedule a requirements gathering session"
        }
        
    def _decide_scope(self, context: Dict) -> Dict:
        """Make scope decisions based on constraints."""
        
        all_features = context.get("proposed_features", [])
        time_constraint = context.get("timeline_weeks", 12)
        
        # Estimate feature complexity (simplified)
        must_have = []
        nice_to_have = []
        
        for feature in all_features:
            if any(word in feature.lower() for word in ["core", "basic", "essential"]):
                must_have.append(feature)
            else:
                nice_to_have.append(feature)
                
        return {
            "mvp_scope": must_have,
            "future_releases": nice_to_have,
            "rationale": f"MVP focuses on core features deliverable in {time_constraint} weeks"
        }