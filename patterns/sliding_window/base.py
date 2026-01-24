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


# Import the comprehensive ProblemClassification from pattern_recognition
# This avoids duplication and uses the more complete implementation
from .utils.pattern_recognition import ProblemClassification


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