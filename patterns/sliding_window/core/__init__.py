"""
Core sliding window implementations.

This module contains the fundamental sliding window pattern implementations,
including both fixed-size and variable-size window templates and utilities.
"""

from .fixed_window import (
    fixed_window_template,
    fixed_window_sum,
    fixed_window_average,
    fixed_window_max,
    fixed_window_min,
)

__all__ = [
    "fixed_window_template",
    "fixed_window_sum", 
    "fixed_window_average",
    "fixed_window_max",
    "fixed_window_min",
]