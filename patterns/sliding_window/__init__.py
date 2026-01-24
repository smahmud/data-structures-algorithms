"""
Sliding Window Pattern Implementation

This module provides comprehensive implementations of sliding window algorithms,
including both fixed-size and variable-size window patterns. It serves as an
educational resource and interview preparation tool.

The sliding window pattern is an algorithmic technique that maintains a window
of elements and slides it across a data structure to solve optimization problems
efficiently, typically reducing time complexity from O(n²) to O(n).

Exports:
    Core functionality will be available through submodules:
    - core.fixed_window: Fixed-size window implementations
    - core.variable_window: Variable-size window implementations
    - templates: Reusable template functions
    - examples: Practice problems organized by difficulty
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

# Import WindowState from the enhanced implementation
from .core.variable_window import (
    WindowState,
    variable_window_template,
)

# Core fixed window implementations
from .core.fixed_window import (
    fixed_window_template,
    fixed_window_sum,
    fixed_window_average,
    fixed_window_max,
    fixed_window_min,
)

# Public API will be populated as modules are implemented
__all__ = [
    "SlidingWindowError",
    "InvalidWindowSizeError", 
    "InvalidInputError",
    "SlidingWindowProblem",
    "WindowState",
    "ProblemClassification",
    "WindowTemplate",
    "fixed_window_template",
    "fixed_window_sum",
    "fixed_window_average", 
    "fixed_window_max",
    "fixed_window_min",
    "variable_window_template",
]