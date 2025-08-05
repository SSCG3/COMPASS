"""Quality Monitor - Continuously evaluates output quality and triggers necessary debates."""

from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass
from enum import Enum
import re


class QualityDimension(Enum):
    """Different dimensions of quality to monitor."""
    FUNCTIONAL_CORRECTNESS = "functional_correctness"
    CODE_QUALITY = "code_quality"
    ARCHITECTURE = "architecture"
    SECURITY = "security"
    PERFORMANCE = "performance"
    DOCUMENTATION = "documentation"


@dataclass
class QualityMetrics:
    """Container for quality metrics."""
    pass_rate: float
    test_coverage: float
    cyclomatic_complexity: float
    code_duplication: float
    architecture_score: float
    security_score: float
    documentation_completeness: float
    overall_score: float
    
    def to_dict(self) -> Dict[str, float]:
        """Convert metrics to dictionary."""
        return {
            "pass_rate": self.pass_rate,
            "test_coverage": self.test_coverage,
            "cyclomatic_complexity": self.cyclomatic_complexity,
            "code_duplication": self.code_duplication,
            "architecture_score": self.architecture_score,
            "security_score": self.security_score,
            "documentation_completeness": self.documentation_completeness,
            "overall_score": self.overall_score
        }


@dataclass
class QualityIssue:
    """Represents a quality issue that needs attention."""
    dimension: QualityDimension
    severity: float  # 0.0 to 1.0
    description: str
    affected_components: List[str]
    suggested_action: str


class QualityMonitor:
    """Monitors software quality and triggers interventions when needed."""
    
    def __init__(self, config: Optional[Dict] = None):
        self.config = config or {}
        
        # Default quality thresholds
        self.thresholds = {
            "min_pass_rate": self.config.get("min_pass_rate", 0.85),
            "min_test_coverage": self.config.get("min_test_coverage", 0.80),
            "max_complexity": self.config.get("max_complexity", 10),
            "max_duplication": self.config.get("max_duplication", 0.05),
            "min_architecture_score": self.config.get("min_architecture_score", 4.0),
            "min_security_score": self.config.get("min_security_score", 4.0),
            "min_documentation": self.config.get("min_documentation", 0.70)
        }
        
    def evaluate(self, artifacts: Dict) -> QualityMetrics:
        """Evaluate quality of generated artifacts."""
        
        # Extract code, tests, and documentation
        code = artifacts.get("code", {})
        tests = artifacts.get("tests", {})
        docs = artifacts.get("documentation", {})
        architecture = artifacts.get("architecture", {})
        
        # Calculate individual metrics
        pass_rate = self._calculate_pass_rate(code, tests)
        test_coverage = self._calculate_test_coverage(code, tests)
        complexity = self._calculate_complexity(code)
        duplication = self._calculate_duplication(code)
        arch_score = self._evaluate_architecture(architecture, code)
        security_score = self._evaluate_security(code)
        doc_completeness = self._evaluate_documentation(docs, code)
        
        # Calculate overall score
        overall_score = self._calculate_overall_score({
            "pass_rate": pass_rate,
            "test_coverage": test_coverage,
            "complexity": complexity,
            "duplication": duplication,
            "architecture": arch_score,
            "security": security_score,
            "documentation": doc_completeness
        })
        
        return QualityMetrics(
            pass_rate=pass_rate,
            test_coverage=test_coverage,
            cyclomatic_complexity=complexity,
            code_duplication=duplication,
            architecture_score=arch_score,
            security_score=security_score,
            documentation_completeness=doc_completeness,
            overall_score=overall_score
        )
        
    def identify_issues(self, metrics: QualityMetrics) -> List[QualityIssue]:
        """Identify quality issues based on metrics."""
        issues = []
        
        # Check pass rate
        if metrics.pass_rate < self.thresholds["min_pass_rate"]:
            issues.append(QualityIssue(
                dimension=QualityDimension.FUNCTIONAL_CORRECTNESS,
                severity=1.0 - metrics.pass_rate,
                description=f"Pass rate {metrics.pass_rate:.1%} is below threshold {self.thresholds['min_pass_rate']:.1%}",
                affected_components=["tests"],
                suggested_action="Review failing tests and fix implementation bugs"
            ))
            
        # Check test coverage
        if metrics.test_coverage < self.thresholds["min_test_coverage"]:
            issues.append(QualityIssue(
                dimension=QualityDimension.CODE_QUALITY,
                severity=(self.thresholds["min_test_coverage"] - metrics.test_coverage) / self.thresholds["min_test_coverage"],
                description=f"Test coverage {metrics.test_coverage:.1%} is below threshold {self.thresholds['min_test_coverage']:.1%}",
                affected_components=["tests"],
                suggested_action="Add more test cases to improve coverage"
            ))
            
        # Check complexity
        if metrics.cyclomatic_complexity > self.thresholds["max_complexity"]:
            issues.append(QualityIssue(
                dimension=QualityDimension.CODE_QUALITY,
                severity=min((metrics.cyclomatic_complexity - self.thresholds["max_complexity"]) / self.thresholds["max_complexity"], 1.0),
                description=f"Code complexity {metrics.cyclomatic_complexity:.1f} exceeds threshold {self.thresholds['max_complexity']}",
                affected_components=["code"],
                suggested_action="Refactor complex methods and functions"
            ))
            
        # Check duplication
        if metrics.code_duplication > self.thresholds["max_duplication"]:
            issues.append(QualityIssue(
                dimension=QualityDimension.CODE_QUALITY,
                severity=min(metrics.code_duplication / self.thresholds["max_duplication"] - 1.0, 1.0),
                description=f"Code duplication {metrics.code_duplication:.1%} exceeds threshold {self.thresholds['max_duplication']:.1%}",
                affected_components=["code"],
                suggested_action="Extract common code into reusable functions"
            ))
            
        # Check architecture
        if metrics.architecture_score < self.thresholds["min_architecture_score"]:
            issues.append(QualityIssue(
                dimension=QualityDimension.ARCHITECTURE,
                severity=(self.thresholds["min_architecture_score"] - metrics.architecture_score) / self.thresholds["min_architecture_score"],
                description=f"Architecture score {metrics.architecture_score:.1f}/5 is below threshold {self.thresholds['min_architecture_score']}/5",
                affected_components=["architecture"],
                suggested_action="Review and improve architectural design"
            ))
            
        return issues
        
    def should_trigger_debate(self, issues: List[QualityIssue]) -> Tuple[bool, Optional[str]]:
        """Determine if quality issues warrant triggering a debate."""
        
        # Check for critical issues
        critical_issues = [issue for issue in issues if issue.severity > 0.7]
        
        if not critical_issues:
            return False, None
            
        # Find the most critical issue
        most_critical = max(critical_issues, key=lambda x: x.severity)
        
        # Map quality dimension to debate topic
        debate_topics = {
            QualityDimension.FUNCTIONAL_CORRECTNESS: "algorithm_correctness",
            QualityDimension.CODE_QUALITY: "code_refactoring",
            QualityDimension.ARCHITECTURE: "architecture_redesign",
            QualityDimension.SECURITY: "security_improvement",
            QualityDimension.PERFORMANCE: "performance_optimization"
        }
        
        debate_topic = debate_topics.get(most_critical.dimension, "quality_improvement")
        
        return True, debate_topic
        
    def _calculate_pass_rate(self, code: Dict, tests: Dict) -> float:
        """Calculate test pass rate."""
        # Simplified simulation - in practice would run actual tests
        if not tests:
            return 0.0
            
        # Estimate based on test/code ratio and complexity
        test_count = sum(content.count("def test_") for content in tests.values())
        function_count = sum(content.count("def ") for content in code.values())
        
        if function_count == 0:
            return 0.0
            
        # Higher test/function ratio suggests better coverage and likely pass rate
        ratio = test_count / function_count
        base_rate = min(0.6 + 0.3 * ratio, 0.95)
        
        # Adjust based on code patterns that suggest quality
        quality_indicators = ["try:", "except:", "assert", "if __name__"]
        quality_score = sum(
            1 for content in code.values() 
            for indicator in quality_indicators 
            if indicator in content
        ) / (len(code) * len(quality_indicators))
        
        return min(base_rate + 0.1 * quality_score, 0.99)
        
    def _calculate_test_coverage(self, code: Dict, tests: Dict) -> float:
        """Calculate test coverage percentage."""
        if not code or not tests:
            return 0.0
            
        # Count testable units (functions/methods)
        testable_units = sum(
            content.count("def ") + content.count("class ")
            for content in code.values()
        )
        
        # Count test cases
        test_cases = sum(
            content.count("def test_") + content.count("class Test")
            for content in tests.values()
        )
        
        if testable_units == 0:
            return 0.0
            
        # Estimate coverage
        coverage = min(test_cases / testable_units * 0.85, 0.95)
        
        return coverage
        
    def _calculate_complexity(self, code: Dict) -> float:
        """Calculate average cyclomatic complexity."""
        if not code:
            return 0.0
            
        total_complexity = 0
        function_count = 0
        
        for content in code.values():
            # Count decision points
            complexity_indicators = [
                r'\bif\b', r'\belif\b', r'\belse\b',
                r'\bfor\b', r'\bwhile\b',
                r'\btry\b', r'\bexcept\b',
                r'\band\b', r'\bor\b'
            ]
            
            # Find functions
            functions = re.findall(r'def \w+\([^)]*\):', content)
            function_count += len(functions)
            
            # Calculate complexity for each function (simplified)
            for func in functions:
                func_complexity = 1  # Base complexity
                func_start = content.find(func)
                # Look for complexity in next 50 lines (rough estimate)
                func_content = content[func_start:func_start+2000]
                
                for pattern in complexity_indicators:
                    func_complexity += len(re.findall(pattern, func_content))
                    
                total_complexity += min(func_complexity, 20)  # Cap per function
                
        return total_complexity / function_count if function_count > 0 else 1.0
        
    def _calculate_duplication(self, code: Dict) -> float:
        """Calculate code duplication percentage."""
        if not code:
            return 0.0
            
        # Extract all code blocks
        code_blocks = []
        for content in code.values():
            # Extract function bodies (simplified)
            functions = re.findall(r'def \w+\([^)]*\):.*?(?=\ndef|\nclass|\Z)', content, re.DOTALL)
            code_blocks.extend(functions)
            
        if not code_blocks:
            return 0.0
            
        # Check for similar blocks (simplified)
        duplicates = 0
        for i in range(len(code_blocks)):
            for j in range(i + 1, len(code_blocks)):
                similarity = self._calculate_similarity(code_blocks[i], code_blocks[j])
                if similarity > 0.8:  # 80% similar
                    duplicates += 1
                    
        total_comparisons = len(code_blocks) * (len(code_blocks) - 1) / 2
        duplication_rate = duplicates / total_comparisons if total_comparisons > 0 else 0.0
        
        return min(duplication_rate, 0.3)  # Cap at 30%
        
    def _calculate_similarity(self, code1: str, code2: str) -> float:
        """Calculate similarity between two code blocks."""
        # Remove whitespace and comments for comparison
        clean1 = re.sub(r'#.*$', '', code1, flags=re.MULTILINE).strip()
        clean2 = re.sub(r'#.*$', '', code2, flags=re.MULTILINE).strip()
        
        # Token-based similarity (simplified)
        tokens1 = set(re.findall(r'\w+', clean1))
        tokens2 = set(re.findall(r'\w+', clean2))
        
        if not tokens1 or not tokens2:
            return 0.0
            
        intersection = len(tokens1 & tokens2)
        union = len(tokens1 | tokens2)
        
        return intersection / union if union > 0 else 0.0
        
    def _evaluate_architecture(self, architecture: Dict, code: Dict) -> float:
        """Evaluate architecture quality."""
        score = 3.0  # Base score
        
        # Check for architectural decisions
        if architecture:
            score += 0.5
            
        # Check for design patterns in code
        patterns = ["Factory", "Singleton", "Observer", "Strategy", "Repository"]
        pattern_count = sum(
            1 for pattern in patterns
            for content in code.values()
            if pattern in content
        )
        score += min(pattern_count * 0.2, 1.0)
        
        # Check for proper module structure
        if len(code) > 5:  # Multiple modules
            score += 0.3
            
        # Check for interface definitions
        interface_count = sum(
            content.count("class") + content.count("@abstractmethod")
            for content in code.values()
        )
        if interface_count > 3:
            score += 0.2
            
        return min(score, 5.0)
        
    def _evaluate_security(self, code: Dict) -> float:
        """Evaluate security aspects of code."""
        score = 4.0  # Base score
        
        # Security anti-patterns to check
        vulnerabilities = {
            r'eval\(': -0.5,
            r'exec\(': -0.5,
            r'pickle\.loads': -0.3,
            r'password\s*=\s*["\']': -0.4,
            r'SECRET.*=.*["\']': -0.4,
            r'sql.*%.*s': -0.3,  # SQL injection risk
        }
        
        for pattern, penalty in vulnerabilities.items():
            for content in code.values():
                if re.search(pattern, content):
                    score += penalty
                    
        # Security best practices
        best_practices = {
            r'hashlib': 0.2,
            r'bcrypt': 0.3,
            r'jwt': 0.2,
            r'csrf': 0.2,
            r'sanitize': 0.1,
        }
        
        for pattern, bonus in best_practices.items():
            for content in code.values():
                if re.search(pattern, content, re.IGNORECASE):
                    score += bonus
                    break
                    
        return max(min(score, 5.0), 1.0)
        
    def _evaluate_documentation(self, docs: Dict, code: Dict) -> float:
        """Evaluate documentation completeness."""
        if not code:
            return 0.0
            
        # Count documented elements
        total_elements = 0
        documented_elements = 0
        
        for content in code.values():
            # Count functions and classes
            functions = len(re.findall(r'def \w+\([^)]*\):', content))
            classes = len(re.findall(r'class \w+[:\(]', content))
            total_elements += functions + classes
            
            # Count docstrings
            docstrings = len(re.findall(r'""".*?"""', content, re.DOTALL))
            documented_elements += docstrings
            
        # Check for separate documentation
        if docs:
            doc_bonus = min(len(docs) * 0.1, 0.2)
        else:
            doc_bonus = 0.0
            
        base_score = documented_elements / total_elements if total_elements > 0 else 0.0
        
        return min(base_score + doc_bonus, 1.0)
        
    def _calculate_overall_score(self, metrics: Dict[str, float]) -> float:
        """Calculate overall quality score."""
        
        # Weights for different metrics
        weights = {
            "pass_rate": 0.25,
            "test_coverage": 0.20,
            "complexity": 0.15,  # Lower is better
            "duplication": 0.10,  # Lower is better
            "architecture": 0.15,
            "security": 0.10,
            "documentation": 0.05
        }
        
        # Normalize metrics
        normalized = {}
        normalized["pass_rate"] = metrics["pass_rate"]
        normalized["test_coverage"] = metrics["test_coverage"]
        normalized["complexity"] = max(0, 1 - metrics["complexity"] / 20)  # Invert and normalize
        normalized["duplication"] = max(0, 1 - metrics["duplication"] / 0.1)  # Invert and normalize
        normalized["architecture"] = metrics["architecture"] / 5
        normalized["security"] = metrics["security"] / 5
        normalized["documentation"] = metrics["documentation"]
        
        # Calculate weighted sum
        overall = sum(
            normalized[metric] * weight
            for metric, weight in weights.items()
        )
        
        return overall