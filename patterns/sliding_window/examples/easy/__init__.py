"""
Easy difficulty sliding window problems.

This module contains beginner-friendly sliding window problems that
demonstrate the basic concepts and patterns. These problems are ideal
for learning the fundamentals of the sliding window technique.
"""

from .maximum_average_subarray import MaximumAverageSubarray
from .maximum_sum_subarray import MaximumSumSubarray
from .subarray_averages import SubarrayAverages
from .longest_subarray_sum_k import LongestSubarraySumK
from .longest_substring_k_distinct import LongestSubstringKDistinct
from .minimum_size_subarray_sum import MinimumSizeSubarraySum

__all__ = [
    # Fixed window problems
    'MaximumAverageSubarray',
    'MaximumSumSubarray', 
    'SubarrayAverages',
    
    # Variable window problems
    'LongestSubarraySumK',
    'LongestSubstringKDistinct',
    'MinimumSizeSubarraySum'
]