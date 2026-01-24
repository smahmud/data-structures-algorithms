"""
Sliding Window Pattern Implementation

This module provides comprehensive implementations of sliding window algorithms,
including both fixed-size and variable-size window patterns. It serves as an
educational resource and interview preparation tool.

The sliding window pattern is an algorithmic technique that maintains a window
of elements and slides it across a data structure to solve optimization problems
efficiently, typically reducing time complexity from O(n²) to O(n).

Usage:
    # Import core functionality
    from patterns.sliding_window import (
        fixed_window_template,
        variable_window_template,
        WindowState,
        PatternRecognizer
    )
    
    # Import specific problem examples
    from patterns.sliding_window.examples.easy import MaximumAverageSubarray
    from patterns.sliding_window.examples.medium import LongestSubstringWithoutRepeating
    
    # Import templates for custom problems
    from patterns.sliding_window.templates import (
        fixed_window_template_basic,
        variable_window_template_basic
    )

Submodules:
    - core: Core sliding window implementations (fixed and variable)
    - templates: Reusable template functions for custom problems
    - examples: Practice problems organized by difficulty (easy/medium/hard)
    - utils: Pattern recognition and helper utilities
"""

__version__ = "1.0.0"
__author__ = "Data Structures and Algorithms Repository"

# Core exceptions
from .exceptions import (
    SlidingWindowError,
    InvalidWindowSizeError,
    InvalidInputError,
)

# Base classes and interfaces
from .base import (
    SlidingWindowProblem,
    ProblemClassification,
    WindowTemplate,
)

# Core implementations - Fixed window
from .core.fixed_window import (
    fixed_window_template,
    fixed_window_sum,
    fixed_window_average,
    fixed_window_max,
    fixed_window_min,
)

# Core implementations - Variable window
from .core.variable_window import (
    WindowState,
    variable_window_template,
)

# Pattern recognition utilities
from .utils.pattern_recognition import (
    PatternRecognizer,
    WindowType,
    ProblemCategory,
    Difficulty,
    ProblemClassification as PatternClassification,
)

# Template functions for educational purposes
from .templates.fixed_template import (
    fixed_window_template_basic,
    example_maximum_sum_subarray,
    example_maximum_average_subarray,
)

from .templates.variable_template import (
    variable_window_template_basic,
    example_longest_subarray_sum_equals_k,
    example_longest_substring_k_distinct,
)

# Public API - Clean interface for users
__all__ = [
    # Core exceptions
    "SlidingWindowError",
    "InvalidWindowSizeError", 
    "InvalidInputError",
    
    # Base classes
    "SlidingWindowProblem",
    "ProblemClassification",
    "WindowTemplate",
    
    # Core functionality
    "fixed_window_template",
    "fixed_window_sum",
    "fixed_window_average", 
    "fixed_window_max",
    "fixed_window_min",
    "variable_window_template",
    "WindowState",
    
    # Pattern recognition
    "PatternRecognizer",
    "WindowType",
    "ProblemCategory", 
    "Difficulty",
    "PatternClassification",
    
    # Educational templates
    "fixed_window_template_basic",
    "variable_window_template_basic",
    "example_maximum_sum_subarray",
    "example_maximum_average_subarray",
    "example_longest_subarray_sum_equals_k",
    "example_longest_substring_k_distinct",
]