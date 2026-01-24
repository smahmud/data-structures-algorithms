"""
Longest Substring with At Most K Distinct Characters (Easy)

Problem Statement:
Given a string and a number k, find the length of the longest substring
that contains at most k distinct characters.

Example 1:
Input: s = "eceba", k = 2
Output: 3
Explanation: The substring "ece" has length 3 with 2 distinct characters

Example 2:
Input: s = "aa", k = 1
Output: 2
Explanation: The entire string "aa" has 1 distinct character

Example 3:
Input: s = "abcdef", k = 3
Output: 3
Explanation: Any substring of length 3 like "abc", "bcd", etc.

This problem demonstrates variable-size sliding window with frequency tracking,
a common pattern for character/element counting problems.
"""

from typing import Dict, List
from collections import defaultdict
from patterns.sliding_window.templates import variable_window_template_with_frequency


class LongestSubstringKDistinct:
    """
    Complete implementation of Longest Substring with At Most K Distinct Characters.
    
    This class demonstrates variable-size sliding window with frequency tracking,
    showing how to maintain character counts and distinct character counts
    efficiently as the window expands and contracts.
    
    Problem Classification:
    - Pattern: Variable-size sliding window with frequency tracking
    - Difficulty: Easy
    - Time Complexity: O(n) with sliding window, O(n²) brute force
    - Space Complexity: O(k) for character frequency map
    - Keywords: longest substring, at most k distinct, frequency tracking
    """
    
    @staticmethod
    def brute_force_solution(s: str, k: int) -> int:
        """
        Brute force approach: Check all possible substrings.
        
        This approach examines every possible substring to count distinct
        characters and find the longest one with at most k distinct characters.
        
        Algorithm:
        1. For each starting position i (0 to n-1)
        2. For each ending position j (i to n-1)
        3. Count distinct characters in substring from i to j
        4. If distinct count <= k, update max_length
        5. Return max_length
        
        Args:
            s: Input string
            k: Maximum number of distinct characters allowed
            
        Returns:
            Length of longest substring with at most k distinct characters
            
        Time Complexity: O(n³) - nested loops plus character counting
        Space Complexity: O(k) - for storing character counts per substring
        
        Example Walkthrough:
        s = "eceba", k = 2
        
        Starting at index 0:
        "e" -> 1 distinct ≤ 2 ✓ (length = 1)
        "ec" -> 2 distinct ≤ 2 ✓ (length = 2)
        "ece" -> 2 distinct ≤ 2 ✓ (length = 3)
        "eceb" -> 3 distinct > 2 ✗
        "eceba" -> 3 distinct > 2 ✗
        
        Starting at index 1:
        "c" -> 1 distinct ≤ 2 ✓ (length = 1)
        "ce" -> 2 distinct ≤ 2 ✓ (length = 2)
        "ceb" -> 3 distinct > 2 ✗
        "ceba" -> 3 distinct > 2 ✗
        
        ... and so on
        
        Maximum length = 3
        """
        if not s or k <= 0:
            return 0
        
        max_length = 0
        
        # Try all possible starting positions
        for i in range(len(s)):
            char_count = {}
            
            # Try all possible ending positions from current start
            for j in range(i, len(s)):
                # Add current character to count
                char_count[s[j]] = char_count.get(s[j], 0) + 1
                
                # Check if we have at most k distinct characters
                if len(char_count) <= k:
                    max_length = max(max_length, j - i + 1)
                else:
                    # Too many distinct characters, no point continuing
                    break
        
        return max_length
    
    @staticmethod
    def sliding_window_solution(s: str, k: int) -> int:
        """
        Optimized sliding window approach: O(n) time complexity.
        
        This uses the two-pointer technique with frequency tracking:
        - Expand window (move right pointer) while distinct count <= k
        - Contract window (move left pointer) when distinct count > k
        - Maintain character frequency map to track distinct count efficiently
        
        Algorithm:
        1. Initialize left = 0, char_freq = {}, max_length = 0
        2. For right in range(len(s)):
           a. Add s[right] to char_freq
           b. While len(char_freq) > k:
              - Remove s[left] from char_freq
              - Increment left
           c. Update max_length with current window size
        3. Return max_length
        
        Args:
            s: Input string
            k: Maximum number of distinct characters allowed
            
        Returns:
            Length of longest substring with at most k distinct characters
            
        Time Complexity: O(n) - each character visited at most twice
        Space Complexity: O(k) - character frequency map size
        
        Step-by-Step Walkthrough:
        s = "eceba", k = 2
        
        Initial: left=0, char_freq={}, max_len=0
        
        Step 1: right=0, add 'e'
        char_freq={'e': 1}, distinct=1 ≤ 2, max_len=1
        
        Step 2: right=1, add 'c'
        char_freq={'e': 1, 'c': 1}, distinct=2 ≤ 2, max_len=2
        
        Step 3: right=2, add 'e'
        char_freq={'e': 2, 'c': 1}, distinct=2 ≤ 2, max_len=3
        
        Step 4: right=3, add 'b'
        char_freq={'e': 2, 'c': 1, 'b': 1}, distinct=3 > 2
        Contract: remove s[0]='e', char_freq={'e': 1, 'c': 1, 'b': 1}, left=1
        Still distinct=3 > 2
        Contract: remove s[1]='c', char_freq={'e': 1, 'b': 1}, left=2
        Now distinct=2 ≤ 2, max_len=max(3, 2)=3
        
        Step 5: right=4, add 'a'
        char_freq={'e': 1, 'b': 1, 'a': 1}, distinct=3 > 2
        Contract: remove s[2]='e', char_freq={'b': 1, 'a': 1}, left=3
        Now distinct=2 ≤ 2, max_len=max(3, 2)=3
        
        Result: max_len = 3
        """
        if not s or k <= 0:
            return 0
        
        left = 0
        char_freq = defaultdict(int)
        max_length = 0
        
        # Expand window with right pointer
        for right in range(len(s)):
            # Add current character to window
            char_freq[s[right]] += 1
            
            # Contract window while we have too many distinct characters
            while len(char_freq) > k:
                char_freq[s[left]] -= 1
                if char_freq[s[left]] == 0:
                    del char_freq[s[left]]
                left += 1
            
            # Update maximum length
            max_length = max(max_length, right - left + 1)
        
        return max_length
    
    @staticmethod
    def template_based_solution(s: str, k: int) -> int:
        """
        Solution using our reusable variable window template.
        
        This demonstrates how to adapt our frequency template for this
        specific problem.
        
        Args:
            s: Input string
            k: Maximum number of distinct characters allowed
            
        Returns:
            Length of longest substring using template approach
        """
        if not s or k <= 0:
            return 0
        
        # Convert string to list for template compatibility
        chars = list(s)
        return variable_window_template_with_frequency(chars, k)
    
    @staticmethod
    def sliding_window_with_details(s: str, k: int) -> dict:
        """
        Enhanced version that returns detailed information about the solution.
        
        Args:
            s: Input string
            k: Maximum number of distinct characters allowed
            
        Returns:
            Dictionary with solution details including the actual substring
        """
        if not s or k <= 0:
            return {'length': 0, 'substring': '', 'start_index': -1, 'end_index': -1, 'distinct_chars': []}
        
        left = 0
        char_freq = defaultdict(int)
        max_length = 0
        best_start = 0
        best_end = -1
        
        for right in range(len(s)):
            char_freq[s[right]] += 1
            
            while len(char_freq) > k:
                char_freq[s[left]] -= 1
                if char_freq[s[left]] == 0:
                    del char_freq[s[left]]
                left += 1
            
            if right - left + 1 > max_length:
                max_length = right - left + 1
                best_start = left
                best_end = right
        
        result_substring = s[best_start:best_end + 1] if best_end != -1 else ''
        distinct_chars = list(set(result_substring)) if result_substring else []
        
        return {
            'length': max_length,
            'substring': result_substring,
            'start_index': best_start,
            'end_index': best_end,
            'distinct_chars': sorted(distinct_chars)
        }
    
    @classmethod
    def solve(cls, s: str, k: int) -> int:
        """
        Main solution method using the optimized sliding window approach.
        
        Args:
            s: Input string
            k: Maximum number of distinct characters allowed
            
        Returns:
            Length of longest substring with at most k distinct characters
        """
        return cls.sliding_window_solution(s, k)
    
    @classmethod
    def compare_solutions(cls, s: str, k: int) -> dict:
        """
        Compare solution approaches for educational purposes.
        
        Args:
            s: Input string
            k: Maximum number of distinct characters allowed
            
        Returns:
            Dictionary with results from all approaches and performance comparison
        """
        import time
        
        results = {}
        
        # Test brute force approach
        start_time = time.time()
        brute_force_result = cls.brute_force_solution(s, k)
        brute_force_time = time.time() - start_time
        results['brute_force'] = {
            'result': brute_force_result,
            'time': brute_force_time,
            'complexity': 'O(n³)'
        }
        
        # Test sliding window approach
        start_time = time.time()
        sliding_window_result = cls.sliding_window_solution(s, k)
        sliding_window_time = time.time() - start_time
        results['sliding_window'] = {
            'result': sliding_window_result,
            'time': sliding_window_time,
            'complexity': 'O(n)'
        }
        
        # Test template-based approach
        start_time = time.time()
        template_result = cls.template_based_solution(s, k)
        template_time = time.time() - start_time
        results['template_based'] = {
            'result': template_result,
            'time': template_time,
            'complexity': 'O(n)'
        }
        
        # Verify results match
        results['all_match'] = (
            brute_force_result == sliding_window_result == template_result
        )
        
        return results
    
    @staticmethod
    def get_problem_info() -> dict:
        """
        Get comprehensive information about this problem.
        
        Returns:
            Dictionary with problem metadata and learning objectives
        """
        return {
            'title': 'Longest Substring with At Most K Distinct Characters',
            'difficulty': 'Easy',
            'pattern': 'Variable-size sliding window with frequency tracking',
            'time_complexity': 'O(n)',
            'space_complexity': 'O(k)',
            'key_concepts': [
                'Variable window size',
                'Character frequency tracking',
                'Distinct element counting',
                'Hash map usage'
            ],
            'learning_objectives': [
                'Master frequency tracking in sliding window',
                'Understand distinct element counting',
                'Practice hash map operations',
                'Learn character-based window conditions'
            ],
            'related_problems': [
                'Longest Substring Without Repeating Characters',
                'Minimum Window Substring',
                'Fruit Into Baskets'
            ],
            'problem_indicators': [
                'At most k distinct characters',
                'Longest substring with constraint',
                'Character frequency tracking needed',
                'Variable window size'
            ]
        }


def demonstrate_solution():
    """
    Demonstrate the Longest Substring K Distinct solution with examples.
    """
    print("=== Longest Substring with At Most K Distinct Characters ===")
    print()
    
    # Test cases
    test_cases = [
        {
            's': "eceba",
            'k': 2,
            'expected': 3,
            'description': 'Standard example with mixed characters'
        },
        {
            's': "aa",
            'k': 1,
            'expected': 2,
            'description': 'All identical characters'
        },
        {
            's': "abcdef",
            'k': 3,
            'expected': 3,
            'description': 'All distinct characters'
        },
        {
            's': "abacadaeaf",
            'k': 2,
            'expected': 4,
            'description': 'Repeating pattern with 2 distinct allowed'
        },
        {
            's': "abcdef",
            'k': 10,
            'expected': 6,
            'description': 'k larger than distinct characters in string'
        }
    ]
    
    solver = LongestSubstringKDistinct()
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"Test Case {i}: {test_case['description']}")
        print(f"Input: s = \"{test_case['s']}\", k = {test_case['k']}")
        print(f"Expected: {test_case['expected']}")
        
        # Get solution
        result = solver.solve(test_case['s'], test_case['k'])
        print(f"Result: {result}")
        
        # Get detailed solution
        details = solver.sliding_window_with_details(test_case['s'], test_case['k'])
        if details['length'] > 0:
            print(f"Longest substring: \"{details['substring']}\" "
                  f"at indices [{details['start_index']}, {details['end_index']}]")
            print(f"Distinct characters: {details['distinct_chars']}")
        
        # Verify correctness
        is_correct = result == test_case['expected']
        print(f"✓ Correct" if is_correct else f"✗ Incorrect")
        
        print("-" * 50)
        print()


if __name__ == "__main__":
    demonstrate_solution()