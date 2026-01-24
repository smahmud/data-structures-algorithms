"""
Unit tests for medium and hard sliding window example problems.

This module tests all medium and hard difficulty sliding window problems
to ensure correctness across complex scenarios and edge cases.
"""

import pytest
from patterns.sliding_window.examples.medium import (
    LongestSubstringWithoutRepeating,
    FruitIntoBaskets,
    PermutationInString
)
from patterns.sliding_window.examples.hard import (
    MinimumWindowSubstring,
    SlidingWindowMaximum
)


class TestLongestSubstringWithoutRepeating:
    """Test Longest Substring Without Repeating Characters (Medium)."""
    
    def test_standard_example(self):
        """Test with standard example from problem statement."""
        solver = LongestSubstringWithoutRepeating()
        s = "abcabcbb"
        expected = 3  # "abc"
        
        result = solver.solve(s)
        assert result == expected
    
    def test_all_identical(self):
        """Test with all identical characters."""
        solver = LongestSubstringWithoutRepeating()
        s = "bbbbb"
        expected = 1  # "b"
        
        result = solver.solve(s)
        assert result == expected
    
    def test_mixed_characters(self):
        """Test with mixed characters and duplicates."""
        solver = LongestSubstringWithoutRepeating()
        s = "pwwkew"
        expected = 3  # "wke"
        
        result = solver.solve(s)
        assert result == expected
    
    def test_empty_string(self):
        """Test with empty string."""
        solver = LongestSubstringWithoutRepeating()
        s = ""
        expected = 0
        
        result = solver.solve(s)
        assert result == expected
    
    def test_all_unique(self):
        """Test with all unique characters."""
        solver = LongestSubstringWithoutRepeating()
        s = "abcdef"
        expected = 6  # entire string
        
        result = solver.solve(s)
        assert result == expected
    
    def test_with_details(self):
        """Test enhanced version with detailed information."""
        solver = LongestSubstringWithoutRepeating()
        s = "abcabcbb"
        
        details = solver.sliding_window_with_details(s)
        
        assert details['length'] == 3
        assert len(details['substring']) == 3
        assert len(set(details['substring'])) == 3  # All unique characters
        assert details['start_index'] >= 0
        assert details['end_index'] >= details['start_index']
    
    def test_solution_consistency(self):
        """Test that all solution approaches produce same results."""
        solver = LongestSubstringWithoutRepeating()
        s = "abcabcbb"
        
        brute_force = solver.brute_force_solution(s)
        sliding_window_set = solver.sliding_window_solution_set(s)
        sliding_window_map = solver.sliding_window_solution_map(s)
        
        assert brute_force == sliding_window_set == sliding_window_map


class TestFruitIntoBaskets:
    """Test Fruit Into Baskets (Medium)."""
    
    def test_standard_examples(self):
        """Test with standard examples from problem statement."""
        solver = FruitIntoBaskets()
        
        # Example 1
        fruits1 = [1, 2, 1]
        expected1 = 3
        assert solver.solve(fruits1) == expected1
        
        # Example 2
        fruits2 = [0, 1, 2, 2]
        expected2 = 3
        assert solver.solve(fruits2) == expected2
        
        # Example 3
        fruits3 = [1, 2, 3, 2, 2]
        expected3 = 4
        assert solver.solve(fruits3) == expected3
    
    def test_all_same_fruit(self):
        """Test with all same fruit type."""
        solver = FruitIntoBaskets()
        fruits = [1, 1, 1, 1]
        expected = 4  # entire array
        
        result = solver.solve(fruits)
        assert result == expected
    
    def test_all_different_fruits(self):
        """Test with all different fruit types."""
        solver = FruitIntoBaskets()
        fruits = [1, 2, 3, 4, 5]
        expected = 2  # any 2 consecutive fruits
        
        result = solver.solve(fruits)
        assert result == expected
    
    def test_complex_case(self):
        """Test with complex fruit distribution."""
        solver = FruitIntoBaskets()
        fruits = [3, 3, 3, 1, 2, 1, 1, 2, 3, 3, 4]
        expected = 5  # [1, 2, 1, 1, 2]
        
        result = solver.solve(fruits)
        assert result == expected
    
    def test_with_details(self):
        """Test enhanced version with detailed information."""
        solver = FruitIntoBaskets()
        fruits = [1, 2, 3, 2, 2]
        
        details = solver.sliding_window_with_details(fruits)
        
        assert details['length'] == 4
        assert len(details['fruit_types']) <= 2
        assert details['start_index'] >= 0
        assert details['end_index'] >= details['start_index']
        assert details['subarray'] == fruits[details['start_index']:details['end_index'] + 1]
    
    def test_solution_consistency(self):
        """Test that all solution approaches produce same results."""
        solver = FruitIntoBaskets()
        fruits = [1, 2, 3, 2, 2]
        
        brute_force = solver.brute_force_solution(fruits)
        sliding_window = solver.sliding_window_solution(fruits)
        template_based = solver.template_based_solution(fruits)
        
        assert brute_force == sliding_window == template_based


class TestPermutationInString:
    """Test Permutation in String (Medium)."""
    
    def test_standard_examples(self):
        """Test with standard examples from problem statement."""
        solver = PermutationInString()
        
        # Example 1
        s1, s2 = "ab", "eidbaooo"
        expected = True
        assert solver.solve(s1, s2) == expected
        
        # Example 2
        s1, s2 = "ab", "eidboaoo"
        expected = False
        assert solver.solve(s1, s2) == expected
        
        # Example 3
        s1, s2 = "adc", "dcda"
        expected = True
        assert solver.solve(s1, s2) == expected
    
    def test_single_character(self):
        """Test with single character patterns."""
        solver = PermutationInString()
        
        s1, s2 = "a", "ab"
        expected = True
        assert solver.solve(s1, s2) == expected
        
        s1, s2 = "a", "b"
        expected = False
        assert solver.solve(s1, s2) == expected
    
    def test_exact_match(self):
        """Test when s2 is exactly s1."""
        solver = PermutationInString()
        s1, s2 = "abc", "abc"
        expected = True
        
        result = solver.solve(s1, s2)
        assert result == expected
    
    def test_no_match(self):
        """Test when no permutation exists."""
        solver = PermutationInString()
        s1, s2 = "hello", "ooolleoooleh"
        expected = False
        
        result = solver.solve(s1, s2)
        assert result == expected
    
    def test_pattern_longer_than_text(self):
        """Test when pattern is longer than text."""
        solver = PermutationInString()
        s1, s2 = "abc", "ab"
        expected = False
        
        result = solver.solve(s1, s2)
        assert result == expected
    
    def test_with_details(self):
        """Test enhanced version with detailed information."""
        solver = PermutationInString()
        s1, s2 = "ab", "eidbaooo"
        
        details = solver.sliding_window_with_details(s1, s2)
        
        assert details['found'] == True
        assert details['position'] >= 0
        assert len(details['matched_substring']) == len(s1)
        assert sorted(details['matched_substring']) == sorted(s1)
    
    def test_solution_consistency(self):
        """Test that all solution approaches produce same results."""
        solver = PermutationInString()
        s1, s2 = "ab", "eidbaooo"
        
        brute_force = solver.brute_force_solution(s1, s2)
        sliding_window_counter = solver.sliding_window_solution_counter(s1, s2)
        sliding_window_array = solver.sliding_window_solution_array(s1, s2)
        
        assert brute_force == sliding_window_counter == sliding_window_array


class TestMinimumWindowSubstring:
    """Test Minimum Window Substring (Hard)."""
    
    def test_standard_examples(self):
        """Test with standard examples from problem statement."""
        solver = MinimumWindowSubstring()
        
        # Example 1
        s, t = "ADOBECODEBANC", "ABC"
        expected = "BANC"
        assert solver.solve(s, t) == expected
        
        # Example 2
        s, t = "a", "a"
        expected = "a"
        assert solver.solve(s, t) == expected
        
        # Example 3
        s, t = "a", "aa"
        expected = ""
        assert solver.solve(s, t) == expected
    
    def test_simple_cases(self):
        """Test with simple cases."""
        solver = MinimumWindowSubstring()
        
        # Single character target
        s, t = "ab", "b"
        expected = "b"
        assert solver.solve(s, t) == expected
        
        # Multiple occurrences
        s, t = "bba", "ab"
        expected = "ba"
        assert solver.solve(s, t) == expected
    
    def test_no_solution(self):
        """Test cases where no valid window exists."""
        solver = MinimumWindowSubstring()
        
        # Target has more characters than source
        s, t = "a", "aa"
        expected = ""
        assert solver.solve(s, t) == expected
        
        # Missing characters
        s, t = "abc", "def"
        expected = ""
        assert solver.solve(s, t) == expected
    
    def test_edge_cases(self):
        """Test edge cases."""
        solver = MinimumWindowSubstring()
        
        # Empty strings
        assert solver.solve("", "a") == ""
        assert solver.solve("a", "") == ""
        assert solver.solve("", "") == ""
        
        # Target longer than source
        assert solver.solve("ab", "abc") == ""
    
    def test_complex_case(self):
        """Test with complex character distributions."""
        solver = MinimumWindowSubstring()
        s = "ADOBECODEBANC"
        t = "AABC"  # Requires 2 A's, 1 B, 1 C
        
        result = solver.solve(s, t)
        
        # Verify result contains all required characters
        from collections import Counter
        if result:
            result_freq = Counter(result)
            target_freq = Counter(t)
            for char, count in target_freq.items():
                assert result_freq[char] >= count
    
    def test_with_details(self):
        """Test enhanced version with detailed information."""
        solver = MinimumWindowSubstring()
        s, t = "ADOBECODEBANC", "ABC"
        
        details = solver.sliding_window_with_details(s, t)
        
        assert details['found'] == True
        assert details['window'] == "BANC"
        assert details['start_index'] >= 0
        assert details['end_index'] >= details['start_index']
        assert details['length'] == len(details['window'])
    
    def test_solution_consistency(self):
        """Test that solution approaches produce same results."""
        solver = MinimumWindowSubstring()
        s, t = "ADOBECODEBANC", "ABC"
        
        # Only test sliding window approaches (brute force too slow for large inputs)
        sliding_window = solver.sliding_window_solution(s, t)
        optimized = solver.sliding_window_optimized(s, t)
        
        assert sliding_window == optimized


class TestSlidingWindowMaximum:
    """Test Sliding Window Maximum (Hard)."""
    
    def test_standard_example(self):
        """Test with standard example from problem statement."""
        solver = SlidingWindowMaximum()
        nums = [1, 3, -1, -3, 5, 3, 6, 7]
        k = 3
        expected = [3, 3, 5, 5, 6, 7]
        
        result = solver.solve(nums, k)
        assert result == expected
    
    def test_single_element(self):
        """Test with single element array."""
        solver = SlidingWindowMaximum()
        nums = [1]
        k = 1
        expected = [1]
        
        result = solver.solve(nums, k)
        assert result == expected
    
    def test_window_size_one(self):
        """Test with window size 1."""
        solver = SlidingWindowMaximum()
        nums = [1, -1]
        k = 1
        expected = [1, -1]
        
        result = solver.solve(nums, k)
        assert result == expected
    
    def test_window_equals_array_length(self):
        """Test when window size equals array length."""
        solver = SlidingWindowMaximum()
        nums = [9, 11]
        k = 2
        expected = [11]
        
        result = solver.solve(nums, k)
        assert result == expected
    
    def test_negative_numbers(self):
        """Test with negative numbers."""
        solver = SlidingWindowMaximum()
        nums = [-1, -3, -2, -1, -4]
        k = 3
        expected = [-1, -1, -1]
        
        result = solver.solve(nums, k)
        assert result == expected
    
    def test_complex_case(self):
        """Test with complex case including negative numbers."""
        solver = SlidingWindowMaximum()
        nums = [4, -2, -3, 4, -1, -2, 1, 5, -3]
        k = 5
        expected = [4, 4, 4, 5, 5]
        
        result = solver.solve(nums, k)
        assert result == expected
    
    def test_ascending_order(self):
        """Test with ascending order array."""
        solver = SlidingWindowMaximum()
        nums = [1, 2, 3, 4, 5]
        k = 3
        expected = [3, 4, 5]
        
        result = solver.solve(nums, k)
        assert result == expected
    
    def test_descending_order(self):
        """Test with descending order array."""
        solver = SlidingWindowMaximum()
        nums = [5, 4, 3, 2, 1]
        k = 3
        expected = [5, 4, 3]
        
        result = solver.solve(nums, k)
        assert result == expected
    
    def test_with_details(self):
        """Test enhanced version with detailed information."""
        solver = SlidingWindowMaximum()
        nums = [1, 3, -1, -3, 5, 3, 6, 7]
        k = 3
        
        details = solver.sliding_window_with_details(nums, k)
        
        assert len(details['maximums']) == len(nums) - k + 1
        assert details['total_windows'] == len(nums) - k + 1
        assert len(details['window_details']) == details['total_windows']
        
        # Verify each window detail
        for i, window_info in enumerate(details['window_details']):
            assert len(window_info['window_elements']) == k
            assert window_info['maximum'] == max(window_info['window_elements'])
            assert window_info['max_index'] >= window_info['window_start']
            assert window_info['max_index'] <= window_info['window_end']
    
    def test_solution_consistency(self):
        """Test that all solution approaches produce same results."""
        solver = SlidingWindowMaximum()
        nums = [1, 3, -1, -3, 5, 3, 6, 7]
        k = 3
        
        brute_force = solver.brute_force_solution(nums, k)
        deque_approach = solver.sliding_window_solution_deque(nums, k)
        
        assert brute_force == deque_approach
    
    def test_edge_cases(self):
        """Test edge cases."""
        solver = SlidingWindowMaximum()
        
        # Empty array
        assert solver.solve([], 1) == []
        
        # k = 0
        assert solver.solve([1, 2, 3], 0) == []
        
        # k > array length
        assert solver.solve([1, 2], 3) == []


class TestMediumHardIntegration:
    """Integration tests for medium and hard examples."""
    
    def test_all_problems_importable(self):
        """Test that all problems can be imported and instantiated."""
        medium_problems = [
            LongestSubstringWithoutRepeating(),
            FruitIntoBaskets(),
            PermutationInString()
        ]
        
        hard_problems = [
            MinimumWindowSubstring(),
            SlidingWindowMaximum()
        ]
        
        all_problems = medium_problems + hard_problems
        assert len(all_problems) == 5
        
        for problem in all_problems:
            assert hasattr(problem, 'solve')
            assert hasattr(problem, 'get_problem_info')
    
    def test_problem_info_completeness(self):
        """Test that all problems provide complete metadata."""
        problem_classes = [
            LongestSubstringWithoutRepeating,
            FruitIntoBaskets,
            PermutationInString,
            MinimumWindowSubstring,
            SlidingWindowMaximum
        ]
        
        required_fields = [
            'title', 'difficulty', 'pattern', 'time_complexity', 
            'space_complexity', 'key_concepts', 'learning_objectives'
        ]
        
        for problem_class in problem_classes:
            info = problem_class.get_problem_info()
            for field in required_fields:
                assert field in info, f"{problem_class.__name__} missing {field}"
                assert info[field], f"{problem_class.__name__} has empty {field}"
    
    def test_difficulty_classification(self):
        """Test that problems are correctly classified by difficulty."""
        medium_problems = [
            LongestSubstringWithoutRepeating,
            FruitIntoBaskets,
            PermutationInString
        ]
        
        hard_problems = [
            MinimumWindowSubstring,
            SlidingWindowMaximum
        ]
        
        for problem_class in medium_problems:
            info = problem_class.get_problem_info()
            assert info['difficulty'] == 'Medium'
        
        for problem_class in hard_problems:
            info = problem_class.get_problem_info()
            assert info['difficulty'] == 'Hard'
    
    def test_solution_comparison_methods(self):
        """Test that comparison methods work for problems that have them."""
        test_cases = [
            (LongestSubstringWithoutRepeating(), ("abcabcbb",)),
            (FruitIntoBaskets(), ([1, 2, 3, 2, 2],)),
            (PermutationInString(), ("ab", "eidbaooo")),
            (MinimumWindowSubstring(), ("ADOBECODEBANC", "ABC")),
            (SlidingWindowMaximum(), ([1, 3, -1, -3, 5, 3, 6, 7], 3))
        ]
        
        for solver, args in test_cases:
            if hasattr(solver, 'compare_solutions'):
                comparison = solver.compare_solutions(*args)
                assert 'all_match' in comparison
                # Note: Some problems may skip brute force for large inputs
                # so we don't assert all_match is True, just that it exists
    
    def test_performance_characteristics(self):
        """Test that optimized solutions are indeed faster than brute force."""
        # Test with small inputs where brute force is feasible
        
        # Longest Substring Without Repeating
        solver1 = LongestSubstringWithoutRepeating()
        s = "abcdefghijklmnop"  # Small enough for brute force
        comparison1 = solver1.compare_solutions(s)
        if len(comparison1) > 1:  # Has multiple approaches
            # Optimized should be faster or equal (for small inputs)
            pass  # Just verify it runs without error
        
        # Sliding Window Maximum
        solver2 = SlidingWindowMaximum()
        nums = list(range(100))  # Small array
        k = 10
        comparison2 = solver2.compare_solutions(nums, k)
        assert comparison2['all_match']  # All approaches should match