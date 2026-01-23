"""
Fixed-size sliding window template and utilities.

This module provides a generic template for solving fixed-size sliding window
problems efficiently. The template can be customized with different operations
to solve various optimization problems involving contiguous subarrays of fixed length.
"""

from typing import Any, Callable, List, TypeVar, Union
from patterns.sliding_window.exceptions import InvalidWindowSizeError, InvalidInputError

# Type variable for generic array elements
T = TypeVar('T')


def fixed_window_template(
    arr: List[T], 
    k: int, 
    operation: Callable[[List[T]], Any],
    comparison: Callable[[Any, Any], bool] = None
) -> Any:
    """
    Generic fixed-size sliding window template.
    
    This template efficiently processes all contiguous subarrays of size k
    in the input array, applying the specified operation to find the optimal result.
    The sliding window technique reduces time complexity from O(n*k) brute force
    to O(n) by reusing computations between adjacent windows.
    
    Args:
        arr: Input array/list of elements
        k: Window size (must be positive and <= len(arr))
        operation: Function to apply to each window. Should take a list of elements
                  and return a comparable result (e.g., sum, max, min, average)
        comparison: Optional comparison function that takes two results and returns True
                   if the first should be preferred over the second. If None, uses
                   standard > comparison (suitable for max, sum operations).
                   For min operations, use lambda a, b: a < b
    
    Returns:
        The optimal result based on the operation and comparison applied to all windows.
        For operations like sum/max, returns the maximum value found.
        For min operations with proper comparison, returns the minimum value found.
    
    Raises:
        InvalidWindowSizeError: If k <= 0 or k > len(arr)
        InvalidInputError: If arr is None or operation is not callable
        
    Time Complexity: O(n) where n is the length of the input array
    Space Complexity: O(k) for storing the current window elements
    
    Example:
        >>> arr = [1, 2, 3, 4, 5]
        >>> k = 3
        >>> # Find maximum sum of any 3 consecutive elements
        >>> result = fixed_window_template(arr, k, sum)
        >>> print(result)  # 12 (sum of [3, 4, 5])
        
        >>> # Find minimum sum of any 3 consecutive elements
        >>> result = fixed_window_template(arr, k, sum, lambda a, b: a < b)
        >>> print(result)  # 6 (sum of [1, 2, 3])
        
        >>> # Find maximum element in any window of size 3
        >>> result = fixed_window_template(arr, k, max)
        >>> print(result)  # 5 (max element in [3, 4, 5])
    """
    # Input validation
    if arr is None:
        raise InvalidInputError(
            "Input array cannot be None", 
            parameter_name="arr", 
            parameter_value=arr
        )
    
    if not callable(operation):
        raise InvalidInputError(
            "Operation must be a callable function",
            parameter_name="operation",
            parameter_value=operation
        )
    
    if not isinstance(k, int):
        raise InvalidWindowSizeError(
            f"Window size must be an integer, got {type(k).__name__}",
            window_size=k,
            array_length=len(arr) if arr is not None else None
        )
    
    if k <= 0:
        raise InvalidWindowSizeError(
            f"Window size must be positive, got {k}",
            window_size=k,
            array_length=len(arr)
        )
    
    if len(arr) == 0:
        raise InvalidInputError(
            "Cannot create window on empty array",
            parameter_name="arr",
            parameter_value=arr
        )
    
    if k > len(arr):
        raise InvalidWindowSizeError(
            f"Window size {k} cannot be larger than array length {len(arr)}",
            window_size=k,
            array_length=len(arr)
        )
    
    # Initialize with first window
    current_window = arr[:k]
    optimal_result = operation(current_window)
    
    # Default comparison function (for max-like operations)
    if comparison is None:
        comparison = lambda a, b: a > b
    
    # Slide the window through the rest of the array
    for i in range(k, len(arr)):
        # Update current window by removing leftmost element and adding new element
        current_window = current_window[1:] + [arr[i]]
        
        # Apply operation to current window
        current_result = operation(current_window)
        
        # Update optimal result based on comparison function
        try:
            if comparison(current_result, optimal_result):
                optimal_result = current_result
        except TypeError:
            # If results are not comparable (e.g., custom objects),
            # keep the first result or let the caller handle comparison
            optimal_result = current_result
    
    return optimal_result


def fixed_window_sum(arr: List[Union[int, float]], k: int) -> Union[int, float]:
    """
    Find the maximum sum of any contiguous subarray of size k.
    
    This is a specialized version of the fixed window template optimized
    for sum operations. It demonstrates how the template can be used for
    common sliding window problems.
    
    Args:
        arr: Array of numeric values
        k: Window size
        
    Returns:
        Maximum sum found among all windows of size k
        
    Time Complexity: O(n)
    Space Complexity: O(1) - optimized to avoid storing window elements
    
    Example:
        >>> arr = [1, 4, 2, 10, 23, 3, 1, 0, 20]
        >>> k = 4
        >>> result = fixed_window_sum(arr, k)
        >>> print(result)  # 39 (sum of [4, 2, 10, 23])
    """
    # Input validation (reuse template validation)
    if arr is None or not isinstance(k, int) or k <= 0 or len(arr) == 0 or k > len(arr):
        # Delegate to template for consistent error handling
        return fixed_window_template(arr, k, sum)
    
    # Optimized implementation for sum operation
    # Calculate sum of first window
    current_sum = sum(arr[:k])
    max_sum = current_sum
    
    # Slide window and update sum incrementally
    for i in range(k, len(arr)):
        # Remove leftmost element, add rightmost element
        current_sum = current_sum - arr[i - k] + arr[i]
        max_sum = max(max_sum, current_sum)
    
    return max_sum


def fixed_window_average(arr: List[Union[int, float]], k: int) -> float:
    """
    Find the maximum average of any contiguous subarray of size k.
    
    Args:
        arr: Array of numeric values
        k: Window size
        
    Returns:
        Maximum average found among all windows of size k
        
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    max_sum = fixed_window_sum(arr, k)
    return max_sum / k


def fixed_window_max(arr: List[T], k: int) -> T:
    """
    Find the maximum element among all windows of size k.
    
    This function finds the largest single element that appears in any
    contiguous subarray of size k.
    
    Args:
        arr: Array of comparable elements
        k: Window size
        
    Returns:
        Maximum element found in any window of size k
        
    Time Complexity: O(n)
    Space Complexity: O(k)
    """
    return fixed_window_template(arr, k, max)


def fixed_window_min(arr: List[T], k: int) -> T:
    """
    Find the minimum element among all windows of size k.
    
    Args:
        arr: Array of comparable elements
        k: Window size
        
    Returns:
        Minimum element found in any window of size k
        
    Time Complexity: O(n)
    Space Complexity: O(k)
    """
    return fixed_window_template(arr, k, min, lambda a, b: a < b)