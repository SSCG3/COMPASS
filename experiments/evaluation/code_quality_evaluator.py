"""Code Quality Evaluator - Automated evaluation of generated code quality."""

import ast
import re
from typing import Dict, List, Tuple
from pathlib import Path
import subprocess
import json
from dataclasses import dataclass

@dataclass
class QualityMetrics:
    """Container for code quality metrics."""
    pass_rate: float
    test_coverage: float
    cyclomatic_complexity: float
    code_duplication: float
    code_smells: int
    security_issues: int
    maintainability_index: float
    
class CodeQualityEvaluator:
    """Evaluates code quality across multiple dimensions."""
    
    def __init__(self):
        self.test_runner = TestRunner()
        self.complexity_analyzer = ComplexityAnalyzer()
        self.static_analyzer = StaticAnalyzer()
        
    def evaluate(self, code_path: Path, test_path: Path) -> QualityMetrics:
        """Perform comprehensive code quality evaluation."""
        
        # Run tests
        test_results = self.test_runner.run_tests(test_path)
        pass_rate = test_results["passed"] / test_results["total"]
        coverage = test_results["coverage"]
        
        # Analyze complexity
        complexity = self.complexity_analyzer.analyze(code_path)
        
        # Static analysis
        static_results = self.static_analyzer.analyze(code_path)
        
        # Calculate maintainability index
        maintainability = self._calculate_maintainability_index(
            complexity,
            static_results["code_duplication"],
            len(static_results["code_smells"])
        )
        
        return QualityMetrics(
            pass_rate=pass_rate,
            test_coverage=coverage,
            cyclomatic_complexity=complexity,
            code_duplication=static_results["code_duplication"],
            code_smells=len(static_results["code_smells"]),
            security_issues=len(static_results["security_issues"]),
            maintainability_index=maintainability
        )
        
    def _calculate_maintainability_index(self,
                                       complexity: float,
                                       duplication: float,
                                       smells: int) -> float:
        """Calculate maintainability index (0-100)."""
        # Simplified maintainability index calculation
        base_score = 100
        
        # Penalize for complexity
        complexity_penalty = min(complexity * 2, 30)
        
        # Penalize for duplication
        duplication_penalty = duplication * 100
        
        # Penalize for code smells
        smell_penalty = min(smells * 5, 20)
        
        score = base_score - complexity_penalty - duplication_penalty - smell_penalty
        
        return max(0, min(100, score))
        
class TestRunner:
    """Runs tests and calculates coverage."""
    
    def run_tests(self, test_path: Path) -> Dict:
        """Execute tests and return results."""
        # Implementation would vary based on language
        # This is a simplified version
        
        try:
            # Run pytest with coverage for Python
            result = subprocess.run(
                ["pytest", str(test_path), "--cov", "--cov-report=json"],
                capture_output=True,
                text=True
            )
            
            # Parse coverage report
            coverage_file = Path("coverage.json")
            if coverage_file.exists():
                with open(coverage_file) as f:
                    coverage_data = json.load(f)
                    coverage = coverage_data["totals"]["percent_covered"]
            else:
                coverage = 0.0
                
            # Parse test results
            passed = result.stdout.count("passed")
            failed = result.stdout.count("failed")
            total = passed + failed
            
            return {
                "passed": passed,
                "failed": failed,
                "total": total,
                "coverage": coverage / 100
            }
            
        except Exception as e:
            print(f"Error running tests: {e}")
            return {
                "passed": 0,
                "failed": 0,
                "total": 0,
                "coverage": 0.0
            }
            
class ComplexityAnalyzer:
    """Analyzes code complexity metrics."""
    
    def analyze(self, code_path: Path) -> float:
        """Calculate average cyclomatic complexity."""
        total_complexity = 0
        function_count = 0
        
        for file_path in code_path.rglob("*.py"):
            try:
                with open(file_path) as f:
                    tree = ast.parse(f.read())
                    
                for node in ast.walk(tree):
                    if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                        complexity = self._calculate_complexity(node)
                        total_complexity += complexity
                        function_count += 1
                        
            except Exception as e:
                print(f"Error analyzing {file_path}: {e}")
                
        return total_complexity / function_count if function_count > 0 else 0
        
    def _calculate_complexity(self, node: ast.AST) -> int:
        """Calculate cyclomatic complexity for a function."""
        complexity = 1  # Base complexity
        
        for child in ast.walk(node):
            if isinstance(child, (ast.If, ast.While, ast.For)):
                complexity += 1
            elif isinstance(child, ast.BoolOp):
                complexity += len(child.values) - 1
            elif isinstance(child, ast.ExceptHandler):
                complexity += 1
                
        return complexity
        
class StaticAnalyzer:
    """Performs static code analysis."""
    
    def analyze(self, code_path: Path) -> Dict:
        """Run static analysis and return issues."""
        results = {
            "code_duplication": 0.0,
            "code_smells": [],
            "security_issues": []
        }
        
        # Analyze code duplication
        results["code_duplication"] = self._analyze_duplication(code_path)
        
        # Detect code smells
        results["code_smells"] = self._detect_code_smells(code_path)
        
        # Security analysis
        results["security_issues"] = self._analyze_security(code_path)
        
        return results
        
    def _analyze_duplication(self, code_path: Path) -> float:
        """Analyze code duplication percentage."""
        # Simplified implementation
        # In practice, use tools like PMD CPD
        
        all_functions = []
        
        for file_path in code_path.rglob("*.py"):
            try:
                with open(file_path) as f:
                    content = f.read()
                    # Extract function bodies
                    functions = re.findall(r'def\s+\w+\([^)]*\):[^:]+', content, re.DOTALL)
                    all_functions.extend(functions)
            except:
                pass
                
        # Check for similar functions
        duplicates = 0
        for i in range(len(all_functions)):
            for j in range(i + 1, len(all_functions)):
                if self._similarity(all_functions[i], all_functions[j]) > 0.8:
                    duplicates += 1
                    
        return duplicates / len(all_functions) if all_functions else 0.0
        
    def _similarity(self, code1: str, code2: str) -> float:
        """Calculate similarity between two code snippets."""
        # Simplified Jaccard similarity
        tokens1 = set(code1.split())
        tokens2 = set(code2.split())
        
        intersection = len(tokens1 & tokens2)
        union = len(tokens1 | tokens2)
        
        return intersection / union if union > 0 else 0.0
        
    def _detect_code_smells(self, code_path: Path) -> List[Dict]:
        """Detect common code smells."""
        smells = []
        
        for file_path in code_path.rglob("*.py"):
            try:
                with open(file_path) as f:
                    content = f.read()
                    lines = content.split('\n')
                    
                # Long method
                for match in re.finditer(r'def\s+(\w+)\([^)]*\):', content):
                    method_name = match.group(1)
                    start = match.start()
                    # Find method end (simplified)
                    method_lines = content[start:].split('\n')
                    method_length = 0
                    for line in method_lines[1:]:
                        if line and not line.startswith((' ', '\t')):
                            break
                        method_length += 1
                        
                    if method_length > 50:
                        smells.append({
                            "type": "long_method",
                            "file": str(file_path),
                            "method": method_name,
                            "lines": method_length
                        })
                        
                # Too many parameters
                for match in re.finditer(r'def\s+\w+\(([^)]+)\):', content):
                    params = match.group(1).split(',')
                    if len(params) > 5:
                        smells.append({
                            "type": "too_many_parameters",
                            "file": str(file_path),
                            "parameters": len(params)
                        })
                        
            except Exception as e:
                print(f"Error analyzing {file_path}: {e}")
                
        return smells
        
    def _analyze_security(self, code_path: Path) -> List[Dict]:
        """Basic security analysis."""
        issues = []
        
        security_patterns = [
            (r'exec\(', 'dangerous_exec'),
            (r'eval\(', 'dangerous_eval'),
            (r'pickle\.loads', 'unsafe_deserialization'),
            (r'password\s*=\s*["\']', 'hardcoded_password'),
            (r'SECRET.*=.*["\']', 'hardcoded_secret')
        ]
        
        for file_path in code_path.rglob("*.py"):
            try:
                with open(file_path) as f:
                    content = f.read()
                    
                for pattern, issue_type in security_patterns:
                    if re.search(pattern, content):
                        issues.append({
                            "type": issue_type,
                            "file": str(file_path)
                        })
                        
            except:
                pass
                
        return issues

# Export evaluator
evaluator = CodeQualityEvaluator()