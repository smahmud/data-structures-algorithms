"""
Unit tests for easy sliding window example problems.

This module tests all easy difficulty sliding window problems to ensure
correctness of both brute force and optimized solutions, and verify
they produce identical results.
"""

import pytest
from patterns.sliding_window.examples.easy import (
    MaximumAverageSubarray,
    MaximumSumSubarray,
    SubarrayAverages,
    LongestSubarraySumK,
    LongestSubstringKDistinct,
    MinimumSizeSubarraySum
)


class TestMaximumAverageSubarray:
    """Test Maximum Average Subarray I (LeetCode 643)."""
    
    def test_standard_example(self):
        """Test with standard example from problem statement."""
        solver = MaximumAverageSubarray()
        nums = [1, 12, -5, -6, 50, 3]
        k = 4
        expected = 12.75
        
        result = solver.solve(nums, k)
        assert abs(result - expected) < 1e-9
    
    def test_single_element(self):
        """Test with single element array."""
        solver = MaximumAverageSubarray()
        nums = [5]
        k = 1
        expected = 5.0
        
        result = solver.solve(nums, k)
        assert abs(result - expected) < 1e-9
    
    def test_all_negative(self):
        """Test with all negative numbers."""
        solver = MaximumAverageSubarray()
        nums = [-1, -2, -3, -4, -5]
        k = 3
        expected = -2.0  # Average of [-1, -2, -3]
        
        result = solver.solve(nums, k)
        assert abs(result - expected) < 1e-9
    
    def test_solution_consistency(self):
        """Test that all solution approaches produce same results."""
        solver = MaximumAverageSubarray()
        nums = [1, 4, 2, 10, 23, 3, 1, 0, 20]
        k = 4
        
        brute_force = solver.brute_force_solution(nums, k)
        sliding_window = solver.sliding_window_solution(nums, k)
        template_based = solver.template_based_solution(nums, k)
        
        assert abs(brute_force - sliding_window) < 1e-9
        assert abs(sliding_window - template_based) < 1e-9
    
    def test_edge_cases(self):
        """Test edge cases."""
        solver = MaximumAverageSubarray()
        
        # Empty array
        assert solver.solve([], 1) == 0.0
        
        # k larger than array
        assert solver.solve([1, 2], 3) == 0.0
        
        # k = 0
        assert solver.solve([1, 2, 3], 0) == 0.0


class TestMaximumSumSubarray:
    """Test Maximum Sum Subarray of Size K."""
    
    def test_standard_example(self):
        """Test with standard example."""
        solver = MaximumSumSubarray()
        nums = [2, 1, 5, 1, 3, 2]
        k = 3
        expected = 9  # [5, 1, 3]
        
        result = solver.solve(nums, k)
        assert result == expected
    
    def test_another_example(self):
        """Test with another example."""
        solver = MaximumSumSubarray()
        nums = [2, 3, 4, 1, 5]
        k = 2
        expected = 7  # [3, 4]
        
        result = solver.solve(nums, k)
        assert result == expected
    
    def test_all_negative(self):
        """Test with all negative numbers."""
        solver = MaximumSumSubarray()
        nums = [-1, -2, -3, -4, -5]
        k = 2
        expected = -3  # [-1, -2]
        
        result = solver.solve(nums, k)
        assert result == expected
    
    def test_with_indices(self):
        """Test enhanced version that returns indices."""
        solver = MaximumSumSubarray()
        nums = [1, 4, 2, 10, 23, 3, 1, 0, 20]
        k = 4
        
        max_sum, start_idx, end_idx = solver.find_maximum_sum_subarray_with_indices(nums, k)
        
        assert max_sum == 39  # [4, 2, 10, 23]
        assert start_idx == 1
        assert end_idx == 4
        assert nums[start_idx:end_idx + 1] == [4, 2, 10, 23]
    
    def test_solution_consistency(self):
        """Test that all solution approaches produce same results."""
        solver = MaximumSumSubarray()
        nums = [1, 4, 2, 10, 23, 3, 1, 0, 20]
        k = 4
        
        brute_force = solver.brute_force_solution(nums, k)
        sliding_window = solver.sliding_window_solution(nums, k)
        template_based = solver.template_based_solution(nums, k)
        
        assert brute_force == sliding_window == template_based


class TestSubarrayAverages:
    """Test Find All Averages of Subarrays of Size K."""
    
    def test_standard_example(self):
        """Test with standard example."""
        solver = SubarrayAverages()
        nums = [1, 3, 2, 6, -1, 4, 1, 8, 2]
        k = 5
        expected = [2.2, 2.8, 2.4, 3.6, 2.8]
        
        result = solver.solve(nums, k)
        
        assert len(result) == len(expected)
        for i, (actual, exp) in enumerate(zip(result, expected)):
            assert abs(actual - exp) < 1e-9, f"Mismatch at index {i}: {actual} vs {exp}"
    
    def test_simple_case(self):
        """Test with simple ascending sequence."""
        solver = SubarrayAverages()
        nums = [1, 2, 3, 4, 5]
        k = 3
        expected = [2.0, 3.0, 4.0]
        
        result = solver.solve(nums, k)
        
        assert len(result) == len(expected)
        for actual, exp in zip(result, expected):
            assert abs(actual - exp) < 1e-9
    
    def test_identical_elements(self):
        """Test with all identical elements."""
        solver = SubarrayAverages()
        nums = [5, 5, 5, 5]
        k = 2
        expected = [5.0, 5.0, 5.0]
        
        result = solver.solve(nums, k)
        
        assert len(result) == len(expected)
        for actual, exp in zip(result, expected):
            assert abs(actual - exp) < 1e-9
    
    def test_with_details(self):
        """Test enhanced version with detailed window information."""
        solver = SubarrayAverages()
        nums = [1, 2, 3, 4, 5]
        k = 3
        
        details = solver.sliding_window_with_details(nums, k)
        
        assert len(details) == 3
        assert details[0]['window'] == [1, 2, 3]
        assert details[0]['sum'] == 6
        assert abs(details[0]['average'] - 2.0) < 1e-9
        
        assert details[1]['window'] == [2, 3, 4]
        assert details[1]['sum'] == 9
        assert abs(details[1]['average'] - 3.0) < 1e-9
    
    def test_solution_consistency(self):
        """Test that both solution approaches produce same results."""
        solver = SubarrayAverages()
        nums = [1, 4, 2, 10, 23, 3, 1, 0, 20]
        k = 4
        
        brute_force = solver.brute_force_solution(nums, k)
        sliding_window = solver.sliding_window_solution(nums, k)
        
        assert len(brute_force) == len(sliding_window)
        for actual, exp in zip(sliding_window, brute_force):
            assert abs(actual - exp) < 1e-9


class TestLongestSubarraySumK:
    """Test Longest Subarray with Sum Equal to K."""
    
    def test_standard_example(self):
        """Test with standard example."""
        solver = LongestSubarraySumK()
        nums = [1, 2, 3, 4, 5]
        k = 9
        expected = 3  # [2, 3, 4]
        
        result = solver.solve(nums, k)
        assert result == expected
    
    def test_identical_elements(self):
        """Test with all identical elements."""
        solver = LongestSubarraySumK()
        nums = [1, 1, 1, 1, 1]
        k = 3
        expected = 3  # [1, 1, 1]
        
        result = solver.solve(nums, k)
        assert result == expected
    
    def test_no_solution(self):
        """Test when no subarray has target sum."""
        solver = LongestSubarraySumK()
        nums = [1, 2, 3]
        k = 10
        expected = 0
        
        result = solver.solve(nums, k)
        assert result == expected
    
    def test_with_details(self):
        """Test enhanced version with detailed information."""
        solver = LongestSubarraySumK()
        nums = [1, 2, 3, 4, 5]
        k = 9
        
        details = solver.sliding_window_with_details(nums, k)
        
        assert details['length'] == 3
        assert sum(details['subarray']) == k
        assert details['start_index'] >= 0
        assert details['end_index'] >= details['start_index']
    
    def test_solution_consistency(self):
        """Test that both solution approaches produce same results."""
        solver = LongestSubarraySumK()
        nums = [1, 4, 2, 10, 23, 3, 1, 0, 20]
        k = 15
        
        brute_force = solver.brute_force_solution(nums, k)
        sliding_window = solver.sliding_window_solution(nums, k)
        
        assert brute_force == sliding_window


class TestLongestSubstringKDistinct:
    """Test Longest Substring with At Most K Distinct Characters."""
    
    def test_standard_example(self):
        """Test with standard example."""
        solver = LongestSubstringKDistinct()
        s = "eceba"
        k = 2
        expected = 3  # "ece"
        
        result = solver.solve(s, k)
        assert result == expected
    
    def test_identical_characters(self):
        """Test with all identical characters."""
        solver = LongestSubstringKDistinct()
        s = "aa"
        k = 1
        expected = 2  # "aa"
        
        result = solver.solve(s, k)
        assert result == expected
    
    def test_all_distinct(self):
        """Test with all distinct characters."""
        solver = LongestSubstringKDistinct()
        s = "abcdef"
        k = 3
        expected = 3  # Any 3 consecutive characters
        
        result = solver.solve(s, k)
        assert result == expected
    
    def test_k_larger_than_distinct(self):
        """Test when k is larger than distinct characters in string."""
        solver = LongestSubstringKDistinct()
        s = "abcdef"
        k = 10
        expected = 6  # Entire string
        
        result = solver.solve(s, k)
        assert result == expected
    
    def test_with_details(self):
        """Test enhanced version with detailed information."""
        solver = LongestSubstringKDistinct()
        s = "eceba"
        k = 2
        
        details = solver.sliding_window_with_details(s, k)
        
        assert details['length'] == 3
        assert len(details['distinct_chars']) <= k
        assert details['start_index'] >= 0
        assert details['end_index'] >= details['start_index']
        assert details['substring'] == s[details['start_index']:details['end_index'] + 1]
    
    def test_solution_consistency(self):
        """Test that all solution approaches produce same results."""
        solver = LongestSubstringKDistinct()
        s = "abacadaeaf"
        k = 2
        
        brute_force = solver.brute_force_solution(s, k)
        sliding_window = solver.sliding_window_solution(s, k)
        template_based = solver.template_based_solution(s, k)
        
        assert brute_force == sliding_window == template_based


class TestMinimumSizeSubarraySum:
    """Test Minimum Size Subarray Sum."""
    
    def test_standard_example(self):
        """Test with standard example."""
        solver = MinimumSizeSubarraySum()
        target = 7
        nums = [2, 3, 1, 2, 4, 3]
        expected = 2  # [4, 3]
        
        result = solver.solve(target, nums)
        assert result == expected
    
    def test_single_element_solution(self):
        """Test when single element meets target."""
        solver = MinimumSizeSubarraySum()
        target = 4
        nums = [1, 4, 4]
        expected = 1  # [4]
        
        result = solver.solve(target, nums)
        assert result == expected
    
    def test_no_solution(self):
        """Test when no subarray meets target."""
        solver = MinimumSizeSubarraySum()
        target = 11
        nums = [1, 1, 1, 1, 1, 1, 1, 1]
        expected = 0
        
        result = solver.solve(target, nums)
        assert result == expected
    
    def test_entire_array_needed(self):
        """Test when entire array is needed."""
        solver = MinimumSizeSubarraySum()
        target = 15
        nums = [1, 2, 3, 4, 5]
        expected = 5  # Entire array
        
        result = solver.solve(target, nums)
        assert result == expected
    
    def test_with_details(self):
        """Test enhanced version with detailed information."""
        solver = MinimumSizeSubarraySum()
        target = 7
        nums = [2, 3, 1, 2, 4, 3]
        
        details = solver.sliding_window_with_details(target, nums)
        
        assert details['length'] == 2
        assert details['sum'] >= target
        assert details['start_index'] >= 0
        assert details['end_index'] >= details['start_index']
        assert details['subarray'] == nums[details['start_index']:details['end_index'] + 1]
    
    def test_solution_consistency(self):
        """Test that both solution approaches produce same results."""
        solver = MinimumSizeSubarraySum()
        target = 7
        nums = [2, 3, 1, 2, 4, 3]
        
        brute_force = solver.brute_force_solution(target, nums)
        sliding_window = solver.sliding_window_solution(target, nums)
        
        assert brute_force == sliding_window


class TestEasyExamplesIntegration:
    """Integration tests for all easy examples."""
    
    def test_all_problems_importable(self):
        """Test that all problems can be imported and instantiated."""
        problems = [
            MaximumAverageSubarray(),
            MaximumSumSubarray(),
            SubarrayAverages(),
            LongestSubarraySumK(),
            LongestSubstringKDistinct(),
            MinimumSizeSubarraySum()
        ]
        
        assert len(problems) == 6
        for problem in problems:
            assert hasattr(problem, 'solve')
            assert hasattr(problem, 'get_problem_info')
    
    def test_problem_info_completeness(self):
        """Test that all problems provide complete metadata."""
        problems = [
            MaximumAverageSubarray,
            MaximumSumSubarray,
            SubarrayAverages,
            LongestSubarraySumK,
            LongestSubstringKDistinct,
            MinimumSizeSubarraySum
        ]
        
        required_fields = [
            'title', 'difficulty', 'pattern', 'time_complexity', 
            'space_complexity', 'key_concepts', 'learning_objectives'
        ]
        
        for problem_class in problems:
            info = problem_class.get_problem_info()
            for field in required_fields:
                assert field in info, f"{problem_class.__name__} missing {field}"
                assert info[field], f"{problem_class.__name__} has empty {field}"
    
    def test_solution_comparison_methods(self):
        """Test that comparison methods work for all problems."""
        test_cases = [
            (MaximumAverageSubarray(), ([1, 2, 3, 4, 5], 3)),
            (MaximumSumSubarray(), ([1, 2, 3, 4, 5], 3)),
            (SubarrayAverages(), ([1, 2, 3, 4, 5], 3)),
            (LongestSubarraySumK(), ([1, 2, 3, 4, 5], 9)),
            (LongestSubstringKDistinct(), ("abcdef", 2)),
            (MinimumSizeSubarraySum(), (7, [2, 3, 1, 2, 4, 3]))
        ]
        
        for solver, args in test_cases:
            if hasattr(solver, 'compare_solutions'):
                comparison = solver.compare_solutions(*args)
                assert 'all_match' in comparison
                assert comparison['all_match'], f"{solver.__class__.__name__} solutions don't match"
    
    def test_edge_cases_handling(self):
        """Test that all problems handle edge cases gracefully."""
        # Test empty inputs
        assert MaximumAverageSubarray().solve([], 1) == 0.0
        assert MaximumSumSubarray().solve([], 1) == 0
        assert SubarrayAverages().solve([], 1) == []
        assert LongestSubarraySumK().solve([], 1) == 0
        assert LongestSubstringKDistinct().solve("", 1) == 0
        assert MinimumSizeSubarraySum().solve(1, []) == 0
        
        # Test invalid k/target values
        assert MaximumAverageSubarray().solve([1, 2, 3], 0) == 0.0
        assert MaximumSumSubarray().solve([1, 2, 3], 0) == 0
        assert SubarrayAverages().solve([1, 2, 3], 0) == []
        assert LongestSubarraySumK().solve([1, 2, 3], 0) == 0
        assert LongestSubstringKDistinct().solve("abc", 0) == 0
        assert MinimumSizeSubarraySum().solve(0, [1, 2, 3]) == 0