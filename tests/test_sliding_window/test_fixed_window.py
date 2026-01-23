"""
Tests for fixed-size sliding window implementations.

This module contains both unit tests and property-based tests for the
fixed-size sliding window template and related functions.
"""

import pytest
from hypothesis import given, strategies as st, settings

from patterns.sliding_window.core.fixed_window import (
    fixed_window_template,
    fixed_window_sum,
    fixed_window_average,
    fixed_window_max,
    fixed_window_min,
)
from patterns.sliding_window.exceptions import InvalidWindowSizeError, InvalidInputError


class TestFixedWindowTemplate:
    """Unit tests for fixed_window_template function."""
    
    def test_fixed_window_template_sum_basic(self):
        """Test fixed window template with sum operation."""
        arr = [1, 2, 3, 4, 5]
        k = 3
        result = fixed_window_template(arr, k, sum)
        # Windows: [1,2,3]=6, [2,3,4]=9, [3,4,5]=12
        assert result == 12
    
    def test_fixed_window_template_max_basic(self):
        """Test fixed window template with max operation."""
        arr = [1, 5, 2, 8, 3]
        k = 3
        result = fixed_window_template(arr, k, max)
        # Windows: [1,5,2]=5, [5,2,8]=8, [2,8,3]=8
        assert result == 8
    
    def test_fixed_window_template_single_element(self):
        """Test fixed window template with single element array."""
        arr = [42]
        k = 1
        result = fixed_window_template(arr, k, sum)
        assert result == 42
    
    def test_fixed_window_template_window_equals_array_length(self):
        """Test when window size equals array length."""
        arr = [1, 2, 3, 4]
        k = 4
        result = fixed_window_template(arr, k, sum)
        assert result == 10  # Sum of entire array
    
    def test_fixed_window_template_custom_operation(self):
        """Test fixed window template with custom operation."""
        arr = [1, 2, 3, 4, 5, 6]
        k = 3
        
        # Custom operation: product of elements
        def product(window):
            result = 1
            for x in window:
                result *= x
            return result
        
        result = fixed_window_template(arr, k, product)
        # Windows: [1,2,3]=6, [2,3,4]=24, [3,4,5]=60, [4,5,6]=120
        assert result == 120


class TestFixedWindowSpecializedFunctions:
    """Unit tests for specialized fixed window functions."""
    
    def test_fixed_window_sum(self):
        """Test fixed_window_sum function."""
        arr = [1, 4, 2, 10, 23, 3, 1, 0, 20]
        k = 4
        result = fixed_window_sum(arr, k)
        # Windows: [1,4,2,10]=17, [4,2,10,23]=39, [2,10,23,3]=38, 
        #          [10,23,3,1]=37, [23,3,1,0]=27, [3,1,0,20]=24
        assert result == 39
    
    def test_fixed_window_average(self):
        """Test fixed_window_average function."""
        arr = [1, 2, 3, 4, 5]
        k = 3
        result = fixed_window_average(arr, k)
        # Max sum is 12, so max average is 12/3 = 4.0
        assert result == 4.0
    
    def test_fixed_window_max(self):
        """Test fixed_window_max function."""
        arr = [3, 1, 4, 1, 5, 9, 2, 6]
        k = 3
        result = fixed_window_max(arr, k)
        # Windows contain max elements: 4, 4, 5, 9, 9, 9
        # The maximum of these is 9
        assert result == 9
    
    def test_fixed_window_min(self):
        """Test fixed_window_min function."""
        arr = [3, 1, 4, 1, 5, 9, 2, 6]
        k = 3
        result = fixed_window_min(arr, k)
        # Windows contain min elements: 1, 1, 1, 1, 2, 2
        # The minimum of these is 1
        assert result == 1


class TestFixedWindowErrorHandling:
    """Unit tests for error handling in fixed window functions."""
    
    def test_none_array_error(self):
        """Test error when array is None."""
        with pytest.raises(InvalidInputError, match="Input array cannot be None"):
            fixed_window_template(None, 3, sum)
    
    def test_non_callable_operation_error(self):
        """Test error when operation is not callable."""
        arr = [1, 2, 3, 4, 5]
        with pytest.raises(InvalidInputError, match="Operation must be a callable function"):
            fixed_window_template(arr, 3, "not_callable")
    
    def test_non_integer_window_size_error(self):
        """Test error when window size is not an integer."""
        arr = [1, 2, 3, 4, 5]
        with pytest.raises(InvalidWindowSizeError, match="Window size must be an integer"):
            fixed_window_template(arr, 3.5, sum)
    
    def test_negative_window_size_error(self):
        """Test error when window size is negative."""
        arr = [1, 2, 3, 4, 5]
        with pytest.raises(InvalidWindowSizeError, match="Window size must be positive"):
            fixed_window_template(arr, -1, sum)
    
    def test_zero_window_size_error(self):
        """Test error when window size is zero."""
        arr = [1, 2, 3, 4, 5]
        with pytest.raises(InvalidWindowSizeError, match="Window size must be positive"):
            fixed_window_template(arr, 0, sum)
    
    def test_empty_array_error(self):
        """Test error when array is empty."""
        with pytest.raises(InvalidInputError, match="Cannot create window on empty array"):
            fixed_window_template([], 1, sum)
    
    def test_oversized_window_error(self):
        """Test error when window size exceeds array length."""
        arr = [1, 2, 3]
        with pytest.raises(InvalidWindowSizeError, match="Window size 5 cannot be larger than array length 3"):
            fixed_window_template(arr, 5, sum)


# Property-based tests
class TestFixedWindowProperties:
    """Property-based tests for fixed window template correctness."""
    
    @settings(max_examples=100, deadline=None)
    @given(
        arr=st.lists(st.integers(min_value=-100, max_value=100), min_size=1, max_size=50),
        k=st.integers(min_value=1, max_value=10)
    )
    def test_fixed_window_template_correctness(self, arr, k):
        """
        Feature: sliding-window-pattern, Property 1: Fixed window template correctness
        
        For any valid array and positive window size k ≤ len(array), 
        the fixed window template should return the mathematically optimal 
        result for the specified operation.
        
        **Validates: Requirements 1.2**
        """
        # Skip if window size is larger than array
        if k > len(arr):
            return
        
        # Test with sum operation
        sliding_result = fixed_window_template(arr, k, sum)
        
        # Brute force calculation for verification
        max_sum = float('-inf')
        for i in range(len(arr) - k + 1):
            window_sum = sum(arr[i:i+k])
            max_sum = max(max_sum, window_sum)
        
        assert sliding_result == max_sum, f"Sliding window result {sliding_result} != brute force result {max_sum}"
    
    @settings(max_examples=100, deadline=None)
    @given(
        arr=st.lists(st.integers(min_value=-100, max_value=100), min_size=1, max_size=50),
        k=st.integers(min_value=1, max_value=10)
    )
    def test_fixed_window_sum_optimization_correctness(self, arr, k):
        """
        Test that the optimized fixed_window_sum produces the same result
        as the generic template with sum operation.
        """
        # Skip if window size is larger than array
        if k > len(arr):
            return
        
        template_result = fixed_window_template(arr, k, sum)
        optimized_result = fixed_window_sum(arr, k)
        
        assert template_result == optimized_result, \
            f"Template result {template_result} != optimized result {optimized_result}"
    
    @settings(max_examples=100, deadline=None)
    @given(
        arr=st.lists(st.integers(min_value=-100, max_value=100), min_size=1, max_size=50),
        k=st.integers(min_value=1, max_value=10)
    )
    def test_fixed_window_max_correctness(self, arr, k):
        """
        Test that fixed_window_max returns the correct maximum element
        across all windows.
        """
        # Skip if window size is larger than array
        if k > len(arr):
            return
        
        result = fixed_window_max(arr, k)
        
        # Brute force calculation
        max_element = float('-inf')
        for i in range(len(arr) - k + 1):
            window_max = max(arr[i:i+k])
            max_element = max(max_element, window_max)
        
        assert result == max_element, f"Result {result} != expected {max_element}"
    
    @settings(max_examples=100, deadline=None)
    @given(
        arr=st.lists(st.integers(min_value=-100, max_value=100), min_size=1, max_size=50),
        k=st.integers(min_value=1, max_value=10)
    )
    def test_fixed_window_min_correctness(self, arr, k):
        """
        Test that fixed_window_min returns the correct minimum element
        across all windows.
        """
        # Skip if window size is larger than array
        if k > len(arr):
            return
        
        result = fixed_window_min(arr, k)
        
        # Brute force calculation
        min_element = float('inf')
        for i in range(len(arr) - k + 1):
            window_min = min(arr[i:i+k])
            min_element = min(min_element, window_min)
        
        assert result == min_element, f"Result {result} != expected {min_element}"
    
    @settings(max_examples=100, deadline=None)
    @given(
        arr=st.lists(st.floats(min_value=-100.0, max_value=100.0, allow_nan=False, allow_infinity=False), 
                    min_size=1, max_size=50),
        k=st.integers(min_value=1, max_value=10)
    )
    def test_fixed_window_average_correctness(self, arr, k):
        """
        Test that fixed_window_average returns the correct maximum average.
        """
        # Skip if window size is larger than array
        if k > len(arr):
            return
        
        result = fixed_window_average(arr, k)
        
        # Brute force calculation
        max_avg = float('-inf')
        for i in range(len(arr) - k + 1):
            window_avg = sum(arr[i:i+k]) / k
            max_avg = max(max_avg, window_avg)
        
        # Use approximate equality for floating point comparison
        assert abs(result - max_avg) < 1e-10, f"Result {result} != expected {max_avg}"
    
    @settings(max_examples=100, deadline=None)
    @given(
        invalid_k=st.one_of(
            st.integers(max_value=0),  # Non-positive window sizes
            st.floats(min_value=0.1, max_value=10.0),  # Non-integer window sizes
            st.text(),  # String window sizes
            st.none()   # None window sizes
        ),
        arr=st.one_of(
            st.lists(st.integers(), min_size=1, max_size=10),  # Valid arrays
            st.none(),  # None arrays
            st.just([])  # Empty arrays
        )
    )
    def test_error_handling_consistency(self, invalid_k, arr):
        """
        Feature: sliding-window-pattern, Property 3: Error handling consistency
        
        For any invalid input (negative window size, empty arrays with positive window size, 
        null inputs), all sliding window functions should raise appropriate exceptions 
        with descriptive error messages.
        
        **Validates: Requirements 1.3**
        """
        # Test that appropriate exceptions are raised for invalid inputs
        
        # Case 1: Invalid window size with valid array
        if arr is not None and len(arr) > 0 and (
            not isinstance(invalid_k, int) or 
            (isinstance(invalid_k, int) and invalid_k <= 0)
        ):
            with pytest.raises((InvalidWindowSizeError, InvalidInputError)):
                fixed_window_template(arr, invalid_k, sum)
        
        # Case 2: Valid window size with invalid array
        if arr is None:
            with pytest.raises(InvalidInputError):
                fixed_window_template(arr, 1, sum)
        
        # Case 3: Empty array with any positive window size
        if arr is not None and len(arr) == 0:
            with pytest.raises(InvalidInputError):
                fixed_window_template(arr, 1, sum)
        
        # Case 4: Window size larger than array length
        if (arr is not None and len(arr) > 0 and 
            isinstance(invalid_k, int) and invalid_k > len(arr)):
            with pytest.raises(InvalidWindowSizeError):
                fixed_window_template(arr, invalid_k, sum)
    
    @settings(max_examples=100, deadline=None)
    @given(
        arr=st.lists(st.integers(), min_size=1, max_size=20),
        k=st.integers(min_value=1, max_value=10)
    )
    def test_non_callable_operation_error_consistency(self, arr, k):
        """
        Test that non-callable operations consistently raise InvalidInputError.
        """
        # Skip if window size is larger than array
        if k > len(arr):
            return
        
        # Test various non-callable values
        non_callable_values = [
            "string",
            123,
            [1, 2, 3],
            {"key": "value"},
            None
        ]
        
        for non_callable in non_callable_values:
            with pytest.raises(InvalidInputError, match="Operation must be a callable function"):
                fixed_window_template(arr, k, non_callable)