"""Main COMPASS framework class."""

from typing import Dict, List, Optional, Callable
from dataclasses import dataclass
import time
import logging

from .core.task_analyzer import TaskAnalyzer
from .core.role_allocator import RoleAllocator
from .core.collaboration_coordinator import CollaborationCoordinator
from .core.quality_monitor import QualityMonitor
from .agents import (
    ProductManagerAgent,
    ArchitectAgent,
    DeveloperAgent,
    TesterAgent,
    ReviewerAgent
)
from .tasks import SoftwareTask
from .exceptions import CompassException, TaskAnalysisError


@dataclass
class Result:
    """Result of COMPASS execution."""
    code: Dict[str, str]
    tests: Dict[str, str]
    documentation: Dict[str, str]
    architecture: Dict
    metrics: Dict
    decisions: Dict
    artifacts: Dict
    

class COMPASS:
    """Main COMPASS framework for multi-agent software development."""
    
    def __init__(self, 
                 llm_provider: str,
                 api_key: str,
                 config: Optional[Dict] = None):
        """Initialize COMPASS framework.
        
        Args:
            llm_provider: LLM provider name (e.g., "openai", "anthropic")
            api_key: API key for the LLM provider
            config: Optional configuration dictionary
        """
        self.llm_provider = llm_provider
        self.api_key = api_key
        self.config = config or {}
        
        # Initialize components
        self.task_analyzer = TaskAnalyzer()
        self.role_allocator = RoleAllocator()
        self.quality_monitor = QualityMonitor(self.config.get("quality_thresholds"))
        
        # Setup logging
        logging.basicConfig(
            level=logging.DEBUG if self.config.get("debug") else logging.INFO
        )
        self.logger = logging.getLogger("COMPASS")
        
        # Agent pool
        self.available_agents = self._initialize_agent_pool()
        
    def run(self, 
            task: SoftwareTask,
            progress_callback: Optional[Callable] = None) -> Result:
        """Execute a software development task.
        
        Args:
            task: SoftwareTask defining the requirements
            progress_callback: Optional callback for progress updates
            
        Returns:
            Result object containing all artifacts and metrics
        """
        self.logger.info(f"Starting COMPASS execution for task: {task.name}")
        start_time = time.time()
        
        try:
            # Phase 1: Task Analysis
            self._report_progress("Task Analysis", 0.1, progress_callback)
            task_features = self.task_analyzer.analyze(
                task.description,
                task.requirements
            )
            self.logger.info(f"Task analysis complete: {task_features.complexity} complexity")
            
            # Phase 2: Role Allocation
            self._report_progress("Role Allocation", 0.2, progress_callback)
            allocated_agents = self.role_allocator.allocate(
                task_features,
                list(self.available_agents.values())
            )
            self.logger.info(f"Allocated {len(allocated_agents)} agents to roles")
            
            # Phase 3: Collaboration Execution
            self._report_progress("Collaboration", 0.3, progress_callback)
            coordinator = CollaborationCoordinator(allocated_agents)
            collaboration_results = coordinator.coordinate(task_features)
            
            # Phase 4: Quality Monitoring
            self._report_progress("Quality Check", 0.8, progress_callback)
            quality_metrics = self.quality_monitor.evaluate(
                collaboration_results["artifacts"]
            )
            
            # Check if quality meets thresholds
            issues = self.quality_monitor.identify_issues(quality_metrics)
            if issues:
                self.logger.warning(f"Found {len(issues)} quality issues")
                
                # Trigger additional debates if needed
                should_debate, debate_topic = self.quality_monitor.should_trigger_debate(issues)
                if should_debate:
                    self.logger.info(f"Triggering debate on: {debate_topic}")
                    # Additional debate round would happen here
                    
            # Phase 5: Finalization
            self._report_progress("Finalization", 0.9, progress_callback)
            result = self._finalize_results(
                collaboration_results,
                quality_metrics,
                time.time() - start_time
            )
            
            self._report_progress("Complete", 1.0, progress_callback)
            self.logger.info(f"COMPASS execution complete in {result.metrics['total_duration']:.1f} hours")
            
            return result
            
        except Exception as e:
            self.logger.error(f"COMPASS execution failed: {str(e)}")
            raise CompassException(f"Execution failed: {str(e)}") from e
            
    def create_agent(self, task_type: str, config: Dict) -> 'Agent':
        """Create a specialized agent for specific task types.
        
        Args:
            task_type: Type of task (e.g., "werewolf_player")
            config: Agent configuration
            
        Returns:
            Configured agent instance
        """
        # This would create specialized agents based on task type
        # For now, return a base agent
        from .agents.base_agent import Agent
        
        class SpecializedAgent(Agent):
            def __init__(self):
                super().__init__(config.get("player_id"))
                self.config = config
                
            def propose_solution(self, task: Dict):
                # Implementation would use LLM
                pass
                
            def evaluate_solution(self, solution):
                # Implementation would use LLM
                pass
                
            def debate(self, topic, opponents):
                # Implementation would use LLM
                pass
                
            def decide_action(self, action_type: str, context: Dict):
                # Implementation would use LLM based on role strategy
                pass
                
        return SpecializedAgent()
        
    def _initialize_agent_pool(self) -> Dict[str, 'Agent']:
        """Initialize the pool of available agents."""
        
        agents = {
            "product_manager": ProductManagerAgent(),
            # Other agents would be initialized here
            # For now, using base agents as placeholders
        }
        
        # Add placeholder agents for other roles
        from .agents.base_agent import Agent
        
        class PlaceholderAgent(Agent):
            def __init__(self, role):
                super().__init__(role)
                self._skills = {role}
                
            def propose_solution(self, task):
                from .agents.base_agent import Solution
                return Solution(
                    proposal=f"Solution from {self.id}",
                    rationale="Placeholder implementation",
                    evidence=[],
                    confidence=0.7
                )
                
            def evaluate_solution(self, solution):
                from .agents.base_agent import Evaluation
                return Evaluation(
                    score=0.7,
                    issues=[],
                    strengths=["Good approach"],
                    suggestions=[]
                )
                
            def debate(self, topic, opponents):
                from .agents.base_agent import Argument
                return Argument(
                    position="I support this approach",
                    supporting_points=["Point 1", "Point 2"],
                    counter_arguments={},
                    conclusion="We should proceed"
                )
                
            def decide_action(self, action_type, context):
                return {"decision": "proceed"}
        
        # Add placeholder agents
        for role in ["architect", "developer", "tester", "reviewer"]:
            if role not in agents:
                agents[role] = PlaceholderAgent(role)
                
        return agents
        
    def _report_progress(self, phase: str, progress: float, callback: Optional[Callable]):
        """Report progress to callback if provided."""
        if callback:
            callback(phase, progress)
            
    def _finalize_results(self, 
                         collaboration_results: Dict,
                         quality_metrics: 'QualityMetrics',
                         duration: float) -> Result:
        """Finalize and package results."""
        
        artifacts = collaboration_results.get("artifacts", {})
        
        # Extract components
        code = artifacts.get("code", {})
        tests = artifacts.get("tests", {})
        documentation = artifacts.get("documentation", {})
        architecture = artifacts.get("architecture", {})
        
        # Add quality metrics
        metrics = quality_metrics.to_dict()
        metrics.update(collaboration_results.get("metrics", {}))
        metrics["total_duration"] = duration / 3600  # Convert to hours
        
        # Extract decisions
        decisions = {}
        for decision_key, decision_value in collaboration_results.get("decisions", {}).items():
            decisions[decision_key] = {
                "choice": decision_value.get("decision", ""),
                "rationale": decision_value.get("rationale", ""),
                "confidence": decision_value.get("confidence", 0.0)
            }
            
        return Result(
            code=code,
            tests=tests,
            documentation=documentation,
            architecture=architecture,
            metrics=metrics,
            decisions=decisions,
            artifacts=artifacts
        )