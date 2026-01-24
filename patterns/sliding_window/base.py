"""
Base classes and interfaces for sliding window operations.

This module defines the fundamental interfaces and abstract base classes
that provide structure and consistency across all sliding window implementations.
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Any, Callable, Dict, List, Optional, TypeVar, Generic

# Type variable for generic array elements
T = TypeVar('T')


class SlidingWindowProblem(ABC, Generic[T]):
    """
    Abstract base class for sliding window problem implementations.
    
    This class provides a consistent interface for all sliding window problems,
    ensuring each implementation includes both educational and optimized solutions
    with proper documentation and complexity analysis.
    """
    
    @abstractmethod
    def brute_force_solution(self, *args, **kwargs) -> Any:
        """
        Brute force approach for comparison and educational purposes.
        
        This method should implement the naive O(n²) or worse approach
        to solve the problem, serving as a baseline for comparison
        with the optimized sliding window solution.
        
        Returns:
            The solution result using brute force approach
            
        Time Complexity: Usually O(n²) or worse
        Space Complexity: Varies by problem
        """
        pass
    
    @abstractmethod
    def sliding_window_solution(self, *args, **kwargs) -> Any:
        """
        Optimized sliding window solution.
        
        This method should implement the efficient sliding window approach
        that reduces time complexity, typically to O(n).
        
        Returns:
            The solution result using sliding window optimization
            
        Time Complexity: Usually O(n)
        Space Complexity: Usually O(1) to O(k)
        """
        pass
    
    @abstractmethod
    def explain_approach(self) -> str:
        """
        Educational explanation of the solution strategy.
        
        Returns:
            Detailed explanation of how the sliding window approach
            works for this specific problem, including key insights
            and optimization techniques used.
        """
        pass
    
    @abstractmethod
    def complexity_analysis(self) -> Dict[str, str]:
        """
        Time and space complexity breakdown.
        
        Returns:
            Dictionary containing time and space complexity analysis
            for both brute force and sliding window approaches.
            
        Example:
            {
                "brute_force_time": "O(n²)",
                "brute_force_space": "O(1)",
                "sliding_window_time": "O(n)",
                "sliding_window_space": "O(1)"
            }
        """
        pass


# WindowState is now implemented in core.variable_window module
# Import it here for backward compatibility
from .core.variable_window import WindowState


@dataclass
class ProblemClassification:
    """
    Classifies sliding window problems for educational purposes.
    
    This class provides metadata about sliding window problems to help
    with organization, learning progression, and pattern recognition.
    
    Attributes:
        window_type: Type of window ("fixed" or "variable")
        difficulty: Problem difficulty ("easy", "medium", "hard")
        problem_category: Category of problem (e.g., "maximum_sum", "minimum_length")
        keywords: List of keywords that indicate this problem type
        time_complexity: Expected time complexity of optimal solution
        space_complexity: Expected space complexity of optimal solution
        related_patterns: List of related algorithmic patterns
    """
    window_type: str  # "fixed" or "variable"
    difficulty: str   # "easy", "medium", "hard"
    problem_category: str  # "maximum_sum", "minimum_length", etc.
    keywords: List[str]
    time_complexity: str
    space_complexity: str
    related_patterns: List[str] = field(default_factory=list)
    
    def __post_init__(self):
        """Validate classification data after initialization."""
        valid_window_types = {"fixed", "variable"}
        valid_difficulties = {"easy", "medium", "hard"}
        
        if self.window_type not in valid_window_types:
            raise ValueError(f"window_type must be one of {valid_window_types}")
            
        if self.difficulty not in valid_difficulties:
            raise ValueError(f"difficulty must be one of {valid_difficulties}")


class WindowTemplate(ABC):
    """
    Abstract base class for sliding window templates.
    
    Templates provide reusable, well-documented implementations that can
    be adapted for different problems of the same window type.
    """
    
    @abstractmethod
    def apply(self, *args, **kwargs) -> Any:
        """
        Apply the template to solve a specific problem.
        
        This method should contain the core sliding window logic
        that can be customized through parameters for different problems.
        """
        pass
    
    @abstractmethod
    def get_template_code(self) -> str:
        """
        Return the template code as a string for educational purposes.
        
        Returns:
            Clean, well-commented template code that students can
            copy and adapt for their own problems.
        """
        pass