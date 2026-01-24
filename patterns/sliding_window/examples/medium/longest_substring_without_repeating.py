"""
Longest Substring Without Repeating Characters - LeetCode 3 (Medium)

Problem Statement:
Given a string s, find the length of the longest substring without repeating characters.

Example 1:
Input: s = "abcabcbb"
Output: 3
Explanation: The answer is "abc", with the length of 3.

Example 2:
Input: s = "bbbbb"
Output: 1
Explanation: The answer is "b", with the length of 1.

Example 3:
Input: s = "pwwkew"
Output: 3
Explanation: The answer is "wke", with the length of 3.
Notice that the answer must be a substring, "pwke" is a subsequence and not a substring.

This is a classic variable-size sliding window problem that demonstrates
character frequency tracking and window contraction when duplicates are found.
"""

from typing import Dict, Set
from collections import defaultdict
from patterns.sliding_window.templates import variable_window_template_with_frequency


class LongestSubstringWithoutRepeating:
    """
    Complete implementation of Longest Substring Without Repeating Characters.
    
    This class demonstrates advanced variable-size sliding window with character
    tracking, showing multiple approaches from brute force to optimized solutions.
    
    Problem Classification:
    - Pattern: Variable-size sliding window with character tracking
    - Difficulty: Medium
    - Time Complexity: O(n) with sliding window, O(n³) brute force
    - Space Complexity: O(min(m,n)) where m is charset size
    - Keywords: longest substring, without repeating, unique characters
    """
    
    @staticmethod
    def brute_force_solution(s: str) -> int:
        """
        Brute force approach: Check all possible substrings.
        
        This approach examines every possible substring to check if it contains
        only unique characters, keeping track of the longest valid substring.
        
        Algorithm:
        1. For each starting position i (0 to n-1)
        2. For each ending position j (i to n-1)
        3. Check if substring from i to j has all unique characters
        4. If unique, update max_length
        5. Return max_length
        
        Args:
            s: Input string
            
        Returns:
            Length of longest substring without repeating characters
            
        Time Complexity: O(n³) - O(n²) substrings × O(n) uniqueness check
        Space Complexity: O(min(m,n)) - for character set storage
        
        Example Walkthrough:
        s = "abcabcbb"
        
        Starting at index 0:
        "a" -> unique ✓ (length = 1)
        "ab" -> unique ✓ (length = 2)
        "abc" -> unique ✓ (length = 3)
        "abca" -> 'a' repeats ✗
        
        Starting at index 1:
        "b" -> unique ✓ (length = 1)
        "bc" -> unique ✓ (length = 2)
        "bca" -> unique ✓ (length = 3)
        "bcab" -> 'b' repeats ✗
        
        ... continue for all positions ...
        
        Maximum length = 3
        """
        if not s:
            return 0
        
        max_length = 0
        
        # Try all possible starting positions
        for i in range(len(s)):
            # Try all possible ending positions from current start
            for j in range(i, len(s)):
                # Check if current substring has all unique characters
                substring = s[i:j+1]
                if len(substring) == len(set(substring)):
                    max_length = max(max_length, len(substring))
                else:
                    # Found duplicate, no point extending further
                    break
        
        return max_length
    
    @staticmethod
    def sliding_window_solution_set(s: str) -> int:
        """
        Optimized sliding window approach using set: O(n) time complexity.
        
        This uses a set to track characters in the current window and contracts
        the window when a duplicate is found.
        
        Algorithm:
        1. Initialize left = 0, char_set = set(), max_length = 0
        2. For right in range(len(s)):
           a. While s[right] in char_set:
              - Remove s[left] from char_set
              - Increment left
           b. Add s[right] to char_set
           c. Update max_length with current window size
        3. Return max_length
        
        Args:
            s: Input string
            
        Returns:
            Length of longest substring without repeating characters
            
        Time Complexity: O(n) - each character visited at most twice
        Space Complexity: O(min(m,n)) - set size limited by charset or string length
        
        Step-by-Step Walkthrough:
        s = "abcabcbb"
        
        Initial: left=0, char_set={}, max_len=0
        
        Step 1: right=0, char='a'
        'a' not in set, add 'a', char_set={'a'}, max_len=1
        
        Step 2: right=1, char='b'
        'b' not in set, add 'b', char_set={'a','b'}, max_len=2
        
        Step 3: right=2, char='c'
        'c' not in set, add 'c', char_set={'a','b','c'}, max_len=3
        
        Step 4: right=3, char='a'
        'a' in set, contract window:
        Remove s[0]='a', left=1, char_set={'b','c'}
        'a' not in set now, add 'a', char_set={'b','c','a'}, max_len=3
        
        Step 5: right=4, char='b'
        'b' in set, contract window:
        Remove s[1]='b', left=2, char_set={'c','a'}
        'b' not in set now, add 'b', char_set={'c','a','b'}, max_len=3
        
        ... continue ...
        
        Result: max_len = 3
        """
        if not s:
            return 0
        
        left = 0
        char_set = set()
        max_length = 0
        
        # Expand window with right pointer
        for right in range(len(s)):
            # Contract window until no duplicate
            while s[right] in char_set:
                char_set.remove(s[left])
                left += 1
            
            # Add current character and update max length
            char_set.add(s[right])
            max_length = max(max_length, right - left + 1)
        
        return max_length
    
    @staticmethod
    def sliding_window_solution_map(s: str) -> int:
        """
        Optimized sliding window with character index mapping.
        
        This approach uses a hash map to store the last seen index of each
        character, allowing for more efficient window updates.
        
        Algorithm:
        1. Initialize left = 0, char_map = {}, max_length = 0
        2. For right in range(len(s)):
           a. If s[right] in char_map and char_map[s[right]] >= left:
              - Update left = char_map[s[right]] + 1
           b. Update char_map[s[right]] = right
           c. Update max_length with current window size
        3. Return max_length
        
        Args:
            s: Input string
            
        Returns:
            Length of longest substring without repeating characters
            
        Time Complexity: O(n) - single pass through string
        Space Complexity: O(min(m,n)) - map size limited by charset
        """
        if not s:
            return 0
        
        left = 0
        char_map = {}
        max_length = 0
        
        for right in range(len(s)):
            char = s[right]
            
            # If character seen before and within current window
            if char in char_map and char_map[char] >= left:
                # Move left pointer past the duplicate
                left = char_map[char] + 1
            
            # Update character's last seen index
            char_map[char] = right
            
            # Update maximum length
            max_length = max(max_length, right - left + 1)
        
        return max_length
    
    @staticmethod
    def sliding_window_with_details(s: str) -> dict:
        """
        Enhanced version that returns detailed information about the solution.
        
        Args:
            s: Input string
            
        Returns:
            Dictionary with solution details including the actual substring
        """
        if not s:
            return {'length': 0, 'substring': '', 'start_index': -1, 'end_index': -1}
        
        left = 0
        char_set = set()
        max_length = 0
        best_start = 0
        best_end = -1
        
        for right in range(len(s)):
            while s[right] in char_set:
                char_set.remove(s[left])
                left += 1
            
            char_set.add(s[right])
            
            if right - left + 1 > max_length:
                max_length = right - left + 1
                best_start = left
                best_end = right
        
        result_substring = s[best_start:best_end + 1] if best_end != -1 else ''
        
        return {
            'length': max_length,
            'substring': result_substring,
            'start_index': best_start,
            'end_index': best_end
        }
    
    @classmethod
    def solve(cls, s: str) -> int:
        """
        Main solution method using the optimized sliding window approach.
        
        Args:
            s: Input string
            
        Returns:
            Length of longest substring without repeating characters
        """
        return cls.sliding_window_solution_set(s)
    
    @classmethod
    def compare_solutions(cls, s: str) -> dict:
        """
        Compare all solution approaches for educational purposes.
        
        Args:
            s: Input string
            
        Returns:
            Dictionary with results from all approaches and performance comparison
        """
        import time
        
        results = {}
        
        # Test brute force approach
        start_time = time.time()
        brute_force_result = cls.brute_force_solution(s)
        brute_force_time = time.time() - start_time
        results['brute_force'] = {
            'result': brute_force_result,
            'time': brute_force_time,
            'complexity': 'O(n³)'
        }
        
        # Test sliding window with set
        start_time = time.time()
        sliding_window_set_result = cls.sliding_window_solution_set(s)
        sliding_window_set_time = time.time() - start_time
        results['sliding_window_set'] = {
            'result': sliding_window_set_result,
            'time': sliding_window_set_time,
            'complexity': 'O(n)'
        }
        
        # Test sliding window with map
        start_time = time.time()
        sliding_window_map_result = cls.sliding_window_solution_map(s)
        sliding_window_map_time = time.time() - start_time
        results['sliding_window_map'] = {
            'result': sliding_window_map_result,
            'time': sliding_window_map_time,
            'complexity': 'O(n)'
        }
        
        # Verify all solutions produce the same result
        results['all_match'] = (
            brute_force_result == sliding_window_set_result == sliding_window_map_result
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
            'title': 'Longest Substring Without Repeating Characters',
            'leetcode_number': 3,
            'difficulty': 'Medium',
            'pattern': 'Variable-size sliding window with character tracking',
            'time_complexity': 'O(n)',
            'space_complexity': 'O(min(m,n))',
            'key_concepts': [
                'Variable window size',
                'Character frequency tracking',
                'Set/Map for duplicate detection',
                'Window contraction on duplicates'
            ],
            'learning_objectives': [
                'Master character tracking in sliding window',
                'Understand duplicate handling strategies',
                'Learn set vs map trade-offs',
                'Practice window contraction logic'
            ],
            'related_problems': [
                'Longest Substring with At Most K Distinct Characters',
                'Minimum Window Substring',
                'Longest Repeating Character Replacement'
            ],
            'problem_indicators': [
                'Longest substring without repeating',
                'Unique characters only',
                'Character frequency constraints',
                'Variable window size needed'
            ]
        }


def demonstrate_solution():
    """
    Demonstrate the Longest Substring Without Repeating solution with examples.
    """
    print("=== Longest Substring Without Repeating Characters - LeetCode 3 ===")
    print()
    
    # Test cases
    test_cases = [
        {
            's': "abcabcbb",
            'expected': 3,
            'description': 'Standard example with repeating pattern'
        },
        {
            's': "bbbbb",
            'expected': 1,
            'description': 'All identical characters'
        },
        {
            's': "pwwkew",
            'expected': 3,
            'description': 'Mixed characters with duplicates'
        },
        {
            's': "",
            'expected': 0,
            'description': 'Empty string'
        },
        {
            's': "abcdef",
            'expected': 6,
            'description': 'All unique characters'
        },
        {
            's': "aab",
            'expected': 2,
            'description': 'Simple case with one duplicate'
        }
    ]
    
    solver = LongestSubstringWithoutRepeating()
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"Test Case {i}: {test_case['description']}")
        print(f"Input: s = \"{test_case['s']}\"")
        print(f"Expected: {test_case['expected']}")
        
        # Get solution
        result = solver.solve(test_case['s'])
        print(f"Result: {result}")
        
        # Get detailed solution
        details = solver.sliding_window_with_details(test_case['s'])
        if details['length'] > 0:
            print(f"Longest substring: \"{details['substring']}\" "
                  f"at indices [{details['start_index']}, {details['end_index']}]")
        
        # Verify correctness
        is_correct = result == test_case['expected']
        print(f"✓ Correct" if is_correct else f"✗ Incorrect")
        
        # Show comparison for first test case
        if i == 1:
            print("\\n--- Solution Comparison ---")
            comparison = solver.compare_solutions(test_case['s'])
            
            for approach, data in comparison.items():
                if approach != 'all_match':
                    print(f"{approach.replace('_', ' ').title()}: {data['result']} "
                          f"({data['complexity']}) - {data['time']:.6f}s")
            
            print(f"All solutions match: {'✓' if comparison['all_match'] else '✗'}")
        
        print("-" * 50)
        print()


if __name__ == "__main__":
    demonstrate_solution()