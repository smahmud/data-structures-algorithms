"""
Sliding window utility functions.

This module provides helper functions for pattern recognition, problem
classification, and other utilities that support the sliding window
pattern implementations.
"""

from .pattern_recognition import (
    PatternRecognizer,
    ProblemClassification,
    WindowType,
    ProblemCategory,
    Difficulty,
    analyze_problem,
    is_sliding_window,
    get_template_recommendation
)

__all__ = [
    'PatternRecognizer',
    'ProblemClassification', 
    'WindowType',
    'ProblemCategory',
    'Difficulty',
    'analyze_problem',
    'is_sliding_window',
    'get_template_recommendation'
]