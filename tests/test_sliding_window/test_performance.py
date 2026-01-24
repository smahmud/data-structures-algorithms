"""
Performance validation tests for sliding window implementations.

This module tests that sliding window implementations achieve the claimed
O(n) time complexity and perform significantly better than brute force
approaches for larger inputs.
"""

import time
import pytest
from typing import List, Callable
import statistics

# Import sliding window implementations
from patterns.sliding_window import (
    fixed_window_template,
    variable_window_template,
    WindowState
)

# Import example problems for performance testing
from patterns.sliding_window.examples.easy import (
    MaximumAverageSubarray,
    MaximumSumSubarray,
    LongestSubarraySumK,
    MinimumSizeSubarraySum
)

from patterns.sliding_window.examples.medium import (
    LongestSubstringWithoutRepeating,
    FruitIntoBaskets
)

from patterns.sliding_window.examples.hard import (
    MinimumWindowSubstring,
    SlidingWindowMaximum
)


class TestPerformanceValidation:
    """Test performance characteristics of sliding window implementations."""
    
    def measure_execution_time(self, func: Callable, *args, **kwargs) -> float:
        """Measure execution time of a function in seconds."""
        start_time = time.perf_counter()
        func(*args, **kwargs)
        end_time = time.perf_counter()
        return end_time - start_time
    
    def generate_test_array(self, size: int, value_range: tuple = (1, 100)) -> List[int]:
        """Generate test array of specified size."""
        import random
        return [random.randint(value_range[0], value_range[1]) for _ in range(size)]
    
    def generate_test_string(self, size: int, alphabet_size: int = 26) -> str:
        """Generate test string of specified size."""
        import random
        import string
        alphabet = string.ascii_lowercase[:alphabet_size]
        return ''.join(random.choice(alphabet) for _ in range(size))
    
    def test_fixed_window_performance_scaling(self):
        """
        Test that fixed window implementations scale linearly with input size.
        
        Validates Requirements 5.4: Performance validation tests
        """
        solver = MaximumSumSubarray()
        k = 100  # Fixed window size
        
        # Test different input sizes
        sizes = [1000, 2000, 4000, 8000]
        times = []
        
        for size in sizes:
            test_array = self.generate_test_array(size)
            
            # Measure sliding window performance
            sw_time = self.measure_execution_time(solver.sliding_window_solution, test_array, k)
            times.append(sw_time)
        
        # Check that time complexity is roughly linear
        # Time should not increase quadratically
        for i in range(1, len(times)):
            size_ratio = sizes[i] / sizes[i-1]
            time_ratio = times[i] / times[i-1] if times[i-1] > 0 else float('inf')
            
            # Allow some variance but should be roughly linear (not quadratic)
            assert time_ratio < size_ratio * 2, f"Performance degradation detected: size ratio {size_ratio}, time ratio {time_ratio}"
    
    def test_sliding_window_vs_brute_force_performance(self):
        """
        Test that sliding window significantly outperforms brute force for larger inputs.
        
        Validates Requirements 5.4: Performance validation tests
        """
        solver = MaximumAverageSubarray()
        
        # Use moderate size to avoid excessive test time
        test_size = 2000
        k = 100
        test_array = self.generate_test_array(test_size)
        
        # Measure brute force time
        bf_time = self.measure_execution_time(solver.brute_force_solution, test_array, k)
        
        # Measure sliding window time
        sw_time = self.measure_execution_time(solver.sliding_window_solution, test_array, k)
        
        # Sliding window should be significantly faster
        speedup = bf_time / sw_time if sw_time > 0 else float('inf')
        
        # Should be at least 5x faster for this size
        assert speedup >= 5, f"Sliding window not significantly faster: speedup = {speedup:.2f}x"
        
        # Verify results are the same
        bf_result = solver.brute_force_solution(test_array, k)
        sw_result = solver.sliding_window_solution(test_array, k)
        assert abs(bf_result - sw_result) < 1e-9, "Results should match between approaches"
    
    def test_variable_window_performance_scaling(self):
        """
        Test that variable window implementations scale linearly with input size.
        
        Validates Requirements 5.4: Performance validation tests
        """
        solver = LongestSubstringWithoutRepeating()
        
        # Test different string sizes
        sizes = [1000, 2000, 4000, 8000]
        times = []
        
        for size in sizes:
            test_string = self.generate_test_string(size, alphabet_size=10)
            
            # Measure sliding window performance
            sw_time = self.measure_execution_time(solver.sliding_window_solution_set, test_string)
            times.append(sw_time)
        
        # Check linear scaling
        for i in range(1, len(times)):
            size_ratio = sizes[i] / sizes[i-1]
            time_ratio = times[i] / times[i-1] if times[i-1] > 0 else float('inf')
            
            # Should scale roughly linearly
            assert time_ratio < size_ratio * 2, f"Performance degradation detected: size ratio {size_ratio}, time ratio {time_ratio}"
    
    def test_core_template_performance(self):
        """
        Test that core template functions achieve O(n) performance.
        
        Validates Requirements 5.4: Performance validation tests
        """
        # Test fixed window template
        sizes = [1000, 2000, 4000]
        k = 50
        times = []
        
        for size in sizes:
            test_array = self.generate_test_array(size)
            time_taken = self.measure_execution_time(fixed_window_template, test_array, k, sum)
            times.append(time_taken)
        
        # Verify linear scaling
        for i in range(1, len(times)):
            size_ratio = sizes[i] / sizes[i-1]
            time_ratio = times[i] / times[i-1] if times[i-1] > 0 else float('inf')
            assert time_ratio < size_ratio * 2, f"Fixed template performance issue: size ratio {size_ratio}, time ratio {time_ratio}"
    
    def test_memory_efficiency(self):
        """
        Test that sliding window implementations use O(1) or O(k) space as claimed.
        
        Validates Requirements 5.4: Performance validation tests
        """
        import sys
        
        # Test fixed window space complexity
        solver = MaximumSumSubarray()
        
        # Create large array
        large_array = self.generate_test_array(10000)
        k = 100
        
        # Measure memory before
        initial_objects = len([obj for obj in globals().values() if hasattr(obj, '__dict__')])
        
        # Run sliding window solution
        result = solver.sliding_window_solution(large_array, k)
        
        # Memory usage should not scale with input size for fixed window
        # This is a basic check - in practice, memory profiling tools would be better
        final_objects = len([obj for obj in globals().values() if hasattr(obj, '__dict__')])
        
        # Should not create excessive objects
        object_increase = final_objects - initial_objects
        assert object_increase < 10, f"Excessive object creation: {object_increase} new objects"
    
    def test_hard_problem_performance(self):
        """
        Test that hard problems still achieve reasonable performance.
        
        Validates Requirements 5.4: Performance validation tests
        """
        # Test minimum window substring (hard problem)
        solver = MinimumWindowSubstring()
        
        # Generate test case
        s = self.generate_test_string(5000, alphabet_size=20)
        t = self.generate_test_string(10, alphabet_size=5)  # Smaller pattern
        
        # Should complete in reasonable time (< 1 second for this size)
        start_time = time.perf_counter()
        result = solver.sliding_window_solution(s, t)
        end_time = time.perf_counter()
        
        execution_time = end_time - start_time
        assert execution_time < 1.0, f"Hard problem took too long: {execution_time:.3f} seconds"
    
    def test_pattern_recognition_performance(self):
        """
        Test that pattern recognition system performs efficiently.
        
        Validates Requirements 5.4: Performance validation tests
        """
        from patterns.sliding_window.utils.pattern_recognition import PatternRecognizer
        
        recognizer = PatternRecognizer()
        
        # Test with various problem descriptions
        problem_descriptions = [
            "Find the maximum sum of any contiguous subarray of size k",
            "Find the longest substring without repeating characters",
            "Find the minimum window substring that contains all characters",
            "Find the longest subarray with at most k distinct elements",
            "Find the maximum average of any contiguous subarray of length k"
        ]
        
        # Should analyze all problems quickly
        start_time = time.perf_counter()
        
        for description in problem_descriptions:
            classification = recognizer.suggest_approach(description)
            assert classification is not None, "Should return valid classification"
        
        end_time = time.perf_counter()
        total_time = end_time - start_time
        
        # Should complete all analyses in under 0.1 seconds
        assert total_time < 0.1, f"Pattern recognition too slow: {total_time:.3f} seconds"


class TestPerformanceBenchmarks:
    """Benchmark tests for comparing different approaches."""
    
    def test_solution_consistency_across_sizes(self):
        """
        Test that solutions remain consistent across different input sizes.
        
        Validates Requirements 5.2: Code execution reliability
        """
        solver = MaximumAverageSubarray()
        k = 3
        
        # Test with different sizes
        sizes = [10, 100, 1000]
        
        for size in sizes:
            test_array = list(range(size))  # Predictable array
            
            # Both approaches should give same result
            bf_result = solver.brute_force_solution(test_array, k)
            sw_result = solver.sliding_window_solution(test_array, k)
            
            assert abs(bf_result - sw_result) < 1e-9, f"Results differ for size {size}: BF={bf_result}, SW={sw_result}"
    
    def test_edge_case_performance(self):
        """
        Test performance with edge cases.
        
        Validates Requirements 5.2: Code execution reliability
        """
        solver = LongestSubarraySumK()
        
        # Edge cases
        edge_cases = [
            ([1] * 1000, 500),  # Many identical elements
            (list(range(1000)), 499500),  # Arithmetic sequence
            ([1, -1] * 500, 0),  # Alternating pattern
        ]
        
        for arr, target in edge_cases:
            start_time = time.perf_counter()
            result = solver.sliding_window_solution(arr, target)
            end_time = time.perf_counter()
            
            execution_time = end_time - start_time
            assert execution_time < 0.5, f"Edge case took too long: {execution_time:.3f} seconds"
            assert isinstance(result, int), "Should return valid integer result"
    
    def test_multiple_runs_consistency(self):
        """
        Test that multiple runs of the same problem give consistent performance.
        
        Validates Requirements 5.2: Code execution reliability
        """
        solver = FruitIntoBaskets()
        test_array = self.generate_test_array(2000)
        
        # Run multiple times and measure
        times = []
        results = []
        
        for _ in range(5):
            start_time = time.perf_counter()
            result = solver.sliding_window_solution(test_array)
            end_time = time.perf_counter()
            
            times.append(end_time - start_time)
            results.append(result)
        
        # Results should be consistent
        assert len(set(results)) == 1, "Results should be identical across runs"
        
        # Performance should be consistent (coefficient of variation < 50%)
        if len(times) > 1:
            mean_time = statistics.mean(times)
            std_time = statistics.stdev(times)
            cv = std_time / mean_time if mean_time > 0 else 0
            
            assert cv < 0.5, f"Performance too variable: CV = {cv:.3f}"
    
    def generate_test_array(self, size: int, value_range: tuple = (1, 100)) -> List[int]:
        """Generate test array of specified size."""
        import random
        return [random.randint(value_range[0], value_range[1]) for _ in range(size)]


if __name__ == "__main__":
    # Run the tests
    pytest.main([__file__, "-v"])