"""
Reusable sliding window templates.

This module provides clean, well-commented template functions that can be
adapted for solving various sliding window problems. These templates serve
as educational resources and starting points for problem-solving.

Available Templates:
- Fixed Window Templates: For problems with constant window size
- Variable Window Templates: For problems with dynamic window size
"""

from .fixed_template import (
    fixed_window_template_basic,
    fixed_window_template_advanced,
    fixed_window_template_optimized_sum,
    example_maximum_sum_subarray,
    example_maximum_average_subarray,
    example_minimum_sum_subarray,
    example_maximum_element_in_windows
)

from .variable_template import (
    variable_window_template_basic,
    variable_window_template_with_frequency,
    variable_window_template_advanced,
    example_longest_subarray_sum_equals_k,
    example_longest_substring_k_distinct,
    example_minimum_window_substring,
    example_longest_substring_without_repeating
)

__all__ = [
    # Fixed window templates
    'fixed_window_template_basic',
    'fixed_window_template_advanced', 
    'fixed_window_template_optimized_sum',
    'example_maximum_sum_subarray',
    'example_maximum_average_subarray',
    'example_minimum_sum_subarray',
    'example_maximum_element_in_windows',
    
    # Variable window templates
    'variable_window_template_basic',
    'variable_window_template_with_frequency',
    'variable_window_template_advanced',
    'example_longest_subarray_sum_equals_k',
    'example_longest_substring_k_distinct',
    'example_minimum_window_substring',
    'example_longest_substring_without_repeating'
]