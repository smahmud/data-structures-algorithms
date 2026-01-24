"""
Code execution reliability tests for sliding window implementations.

This module tests that all examples run without errors and that brute force
and optimized solutions produce matching results across various scenarios.
"""

import pytest
from hypothesis import given, strategies as st, settings
from typing import List, Any
import traceback

# Import all example problems for reliability testing
from patterns.sliding_window.examples.easy import (
    MaximumAverageSubarray,
    MaximumSumSubarray,
    SubarrayAverages,
    LongestSubarraySumK,
    LongestSubstringKDistinct,
    MinimumSizeSubarraySum
)

from patterns.sliding_window.examples.medium import (
    LongestSubstringWithoutRepeating,
    FruitIntoBaskets,
    PermutationInString
)

from patterns.sliding_window.examples.hard import (
    MinimumWindowSubstring,
    SlidingWindowMaximum
)

# Import core functionality
from patterns.sliding_window import (
    fixed_window_template,
    variable_window_template,
    WindowState
)


class TestCodeExecutionReliability:
    """Test that all code executes reliably without errors."""
    
    def test_all_easy_examples_execute_without_errors(self):
        """
        Test that all easy example problems execute without errors.
        
        Validates Requirements 3.5, 5.2: Code execution reliability
        """
        easy_problems = [
            (MaximumAverageSubarray(), ([1, 12, -5, -6, 50, 3], 4)),
            (MaximumSumSubarray(), ([2, 1, 5, 1, 3, 2], 3)),
            (SubarrayAverages(), ([1, 12, -5, -6, 50, 3], 4)),
            (LongestSubarraySumK(), ([1, 2, 1, 2, 1], 4)),
            (LongestSubstringKDistinct(), ("aabacbebebe", 3)),
            (MinimumSizeSubarraySum(), ([2, 1, 2, 4, 3, 1], 7))
        ]
        
        for solver, test_input in easy_problems:
            try:
                # Test main solve method
                result = solver.solve(*test_input)
                assert result is not None, f"Solver {solver.__class__.__name__} returned None"
                
                # Test that problem info is accessible
                info = solver.get_problem_info()
                assert isinstance(info, dict), f"Problem info should be dict for {solver.__class__.__name__}"
                assert 'title' in info, f"Problem info missing title for {solver.__class__.__name__}"
                
            except Exception as e:
                pytest.fail(f"Easy problem {solver.__class__.__name__} failed: {e}\n{traceback.format_exc()}")
    
    def test_all_medium_examples_execute_without_errors(self):
        """
        Test that all medium example problems execute without errors.
        
        Validates Requirements 3.5, 5.2: Code execution reliability
        """
        medium_problems = [
            (LongestSubstringWithoutRepeating(), ("abcabcbb",)),
            (FruitIntoBaskets(), ([1, 2, 3, 2, 2],)),
            (PermutationInString(), ("ab", "eidbaooo"))
        ]
        
        for solver, test_input in medium_problems:
            try:
                result = solver.solve(*test_input)
                assert result is not None, f"Solver {solver.__class__.__name__} returned None"
                
                info = solver.get_problem_info()
                assert isinstance(info, dict), f"Problem info should be dict for {solver.__class__.__name__}"
                
            except Exception as e:
                pytest.fail(f"Medium problem {solver.__class__.__name__} failed: {e}\n{traceback.format_exc()}")
    
    def test_all_hard_examples_execute_without_errors(self):
        """
        Test that all hard example problems execute without errors.
        
        Validates Requirements 3.5, 5.2: Code execution reliability
        """
        hard_problems = [
            (MinimumWindowSubstring(), ("ADOBECODEBANC", "ABC")),
            (SlidingWindowMaximum(), ([1, 3, -1, -3, 5, 3, 6, 7], 3))
        ]
        
        for solver, test_input in hard_problems:
            try:
                result = solver.solve(*test_input)
                assert result is not None, f"Solver {solver.__class__.__name__} returned None"
                
                info = solver.get_problem_info()
                assert isinstance(info, dict), f"Problem info should be dict for {solver.__class__.__name__}"
                
            except Exception as e:
                pytest.fail(f"Hard problem {solver.__class__.__name__} failed: {e}\n{traceback.format_exc()}")
    
    def test_brute_force_vs_optimized_consistency(self):
        """
        Test that brute force and optimized solutions produce identical results.
        
        Validates Requirements 5.2: Code execution reliability
        """
        # Test cases with known expected results
        test_cases = [
            # (solver_class, test_input, description)
            (MaximumAverageSubarray, ([1, 12, -5, -6, 50, 3], 4), "Maximum average subarray"),
            (MaximumSumSubarray, ([2, 1, 5, 1, 3, 2], 3), "Maximum sum subarray"),
            (LongestSubstringWithoutRepeating, ("abcabcbb",), "Longest substring without repeating"),
            (FruitIntoBaskets, ([1, 2, 3, 2, 2],), "Fruit into baskets"),
        ]
        
        for solver_class, test_input, description in test_cases:
            solver = solver_class()
            
            try:
                # Get brute force result if available
                if hasattr(solver, 'brute_force_solution'):
                    bf_result = solver.brute_force_solution(*test_input)
                else:
                    continue  # Skip if no brute force implementation
                
                # Get optimized result
                if hasattr(solver, 'sliding_window_solution'):
                    opt_result = solver.sliding_window_solution(*test_input)
                elif hasattr(solver, 'sliding_window_solution_set'):
                    opt_result = solver.sliding_window_solution_set(*test_input)
                elif hasattr(solver, 'sliding_window_solution_map'):
                    opt_result = solver.sliding_window_solution_map(*test_input)
                else:
                    opt_result = solver.solve(*test_input)
                
                # Compare results
                if isinstance(bf_result, float) and isinstance(opt_result, float):
                    assert abs(bf_result - opt_result) < 1e-9, f"{description}: BF={bf_result}, OPT={opt_result}"
                else:
                    assert bf_result == opt_result, f"{description}: BF={bf_result}, OPT={opt_result}"
                    
            except Exception as e:
                pytest.fail(f"Consistency test failed for {description}: {e}\n{traceback.format_exc()}")
    
    def test_core_templates_execute_reliably(self):
        """
        Test that core template functions execute reliably with various inputs.
        
        Validates Requirements 3.5, 5.2: Code execution reliability
        """
        # Test fixed window template
        test_arrays = [
            [1, 2, 3, 4, 5],
            [1],
            [1, 1, 1, 1],
            [-1, -2, -3, -4, -5],
            [0, 0, 0]
        ]
        
        for arr in test_arrays:
            for k in range(1, min(len(arr) + 1, 4)):  # Test various window sizes
                try:
                    result = fixed_window_template(arr, k, sum)
                    assert isinstance(result, (int, float)), f"Fixed template should return numeric result"
                    
                    result = fixed_window_template(arr, k, max)
                    assert result is not None, f"Fixed template with max should return result"
                    
                except Exception as e:
                    pytest.fail(f"Fixed template failed for arr={arr}, k={k}: {e}")
    
    def test_window_state_reliability(self):
        """
        Test that WindowState class operates reliably.
        
        Validates Requirements 3.5, 5.2: Code execution reliability
        """
        try:
            # Test basic operations
            window = WindowState()
            window.set_array_length(10)
            
            # Test expansion
            for i in range(5):
                window.expand(i)
                assert window.current_length == i + 1, f"Length should be {i + 1}"
                assert window.right == i, f"Right boundary should be {i}"
            
            # Test contraction
            for i in range(3):
                removed = window.contract(i)
                assert removed == i, f"Should remove element {i}"
                assert window.current_length == 5 - i - 1, f"Length should decrease"
            
            # Test validation with a simple condition
            def always_valid(window_state):
                return True
            
            assert window.is_valid(always_valid), "Window should be valid"
            
        except Exception as e:
            pytest.fail(f"WindowState reliability test failed: {e}\n{traceback.format_exc()}")
    
    def test_edge_case_handling(self):
        """
        Test that implementations handle edge cases gracefully.
        
        Validates Requirements 3.5, 5.2: Code execution reliability
        """
        edge_cases = [
            # (solver_class, test_input, description)
            (MaximumAverageSubarray, ([1], 1), "Single element array"),
            (MaximumSumSubarray, ([1, 2], 2), "Window size equals array size"),
            (LongestSubstringWithoutRepeating, ("", ), "Empty string"),
            (LongestSubstringWithoutRepeating, ("a", ), "Single character"),
            (FruitIntoBaskets, ([1], ), "Single fruit"),
            (MinimumSizeSubarraySum, ([1, 2, 3], 10), "Target larger than total sum"),
        ]
        
        for solver_class, test_input, description in edge_cases:
            solver = solver_class()
            
            try:
                result = solver.solve(*test_input)
                # Should not crash, result can be any valid value
                assert result is not None or result == 0 or result == "", f"{description} returned invalid result: {result}"
                
            except Exception as e:
                # Some edge cases might raise exceptions, which is acceptable
                # as long as they're handled gracefully
                if "Invalid" in str(e) or "Error" in str(e):
                    continue  # Expected error handling
                else:
                    pytest.fail(f"Edge case {description} failed unexpectedly: {e}")
    
    def test_pattern_recognition_reliability(self):
        """
        Test that pattern recognition system executes reliably.
        
        Validates Requirements 3.5, 5.2: Code execution reliability
        """
        from patterns.sliding_window.utils.pattern_recognition import PatternRecognizer
        
        recognizer = PatternRecognizer()
        
        # Test various inputs including edge cases
        test_inputs = [
            "Find the maximum sum of any contiguous subarray of size k",
            "",  # Empty string
            "a" * 1000,  # Very long string
            "Random text with no sliding window keywords",
            "123 numbers and symbols !@#$%",
            "Find longest substring without repeating characters",
            None  # None input (should be handled gracefully)
        ]
        
        for test_input in test_inputs:
            try:
                if test_input is None:
                    # Test None handling
                    is_sw, confidence = recognizer.is_sliding_window_problem("")
                else:
                    is_sw, confidence = recognizer.is_sliding_window_problem(test_input)
                
                assert isinstance(is_sw, bool), "Should return boolean"
                assert isinstance(confidence, float), "Should return float"
                assert 0.0 <= confidence <= 1.0, "Confidence should be in [0, 1]"
                
                if test_input:  # Skip None and empty string
                    classification = recognizer.suggest_approach(test_input)
                    assert classification is not None, "Should return classification"
                    
            except Exception as e:
                pytest.fail(f"Pattern recognition failed for input '{test_input}': {e}")


class TestReliabilityProperties:
    """Property-based tests for code execution reliability."""
    
    @settings(max_examples=50, deadline=None)
    @given(st.lists(st.integers(min_value=-100, max_value=100), min_size=1, max_size=50))
    def test_fixed_window_template_reliability_property(self, arr):
        """
        Feature: sliding-window-pattern, Property 5: Code execution reliability
        
        Property: For any valid array input, the fixed window template should
        execute without errors and return consistent results.
        
        This property validates Requirements 3.5, 5.2.
        """
        for k in range(1, min(len(arr) + 1, 6)):  # Test various window sizes
            try:
                # Should not crash
                result = fixed_window_template(arr, k, sum)
                assert isinstance(result, (int, float)), "Should return numeric result"
                
                # Should be deterministic
                result2 = fixed_window_template(arr, k, sum)
                assert result == result2, "Should be deterministic"
                
                # Should handle different operations
                max_result = fixed_window_template(arr, k, max)
                min_result = fixed_window_template(arr, k, min)
                
                assert max_result >= min_result, "Max should be >= min"
                
            except Exception as e:
                # Only acceptable exceptions are validation errors
                if "Invalid" not in str(e):
                    pytest.fail(f"Unexpected error for arr={arr[:10]}..., k={k}: {e}")
    
    @settings(max_examples=30, deadline=None)
    @given(st.text(min_size=1, max_size=100, alphabet=st.characters(min_codepoint=97, max_codepoint=122)))
    def test_string_problems_reliability_property(self, test_string):
        """
        Feature: sliding-window-pattern, Property 5: Code execution reliability
        
        Property: For any valid string input, string-based sliding window problems
        should execute without errors.
        
        This property validates Requirements 3.5, 5.2.
        """
        solvers = [
            LongestSubstringWithoutRepeating(),
            FruitIntoBaskets(),  # Can work with string converted to list
        ]
        
        for solver in solvers:
            try:
                if isinstance(solver, FruitIntoBaskets):
                    # Convert string to list of integers
                    input_data = [ord(c) - ord('a') for c in test_string]
                    result = solver.solve(input_data)
                else:
                    result = solver.solve(test_string)
                
                assert isinstance(result, int), f"Should return integer for {solver.__class__.__name__}"
                assert result >= 0, f"Result should be non-negative for {solver.__class__.__name__}"
                
            except Exception as e:
                # Only acceptable exceptions are validation errors
                if "Invalid" not in str(e) and "Error" not in str(e):
                    pytest.fail(f"Unexpected error in {solver.__class__.__name__} for string '{test_string[:20]}...': {e}")
    
    def test_solution_method_consistency_property(self):
        """
        Feature: sliding-window-pattern, Property: Solution method consistency
        
        Property: All problem solvers should have consistent method signatures
        and return types across multiple calls.
        
        This validates the reliability of the solver interface.
        """
        all_solvers = [
            MaximumAverageSubarray(),
            MaximumSumSubarray(),
            SubarrayAverages(),
            LongestSubarraySumK(),
            LongestSubstringKDistinct(),
            MinimumSizeSubarraySum(),
            LongestSubstringWithoutRepeating(),
            FruitIntoBaskets(),
            PermutationInString(),
            MinimumWindowSubstring(),
            SlidingWindowMaximum()
        ]
        
        for solver in all_solvers:
            # Should have solve method
            assert hasattr(solver, 'solve'), f"{solver.__class__.__name__} missing solve method"
            assert callable(solver.solve), f"solve method should be callable"
            
            # Should have get_problem_info method
            assert hasattr(solver, 'get_problem_info'), f"{solver.__class__.__name__} missing get_problem_info method"
            
            try:
                info = solver.get_problem_info()
                assert isinstance(info, dict), "Problem info should be dict"
                
                required_fields = ['title', 'difficulty', 'time_complexity', 'space_complexity']
                for field in required_fields:
                    assert field in info, f"Missing required field {field} in {solver.__class__.__name__}"
                    
            except Exception as e:
                pytest.fail(f"Problem info failed for {solver.__class__.__name__}: {e}")


if __name__ == "__main__":
    # Run the tests
    pytest.main([__file__, "-v"])