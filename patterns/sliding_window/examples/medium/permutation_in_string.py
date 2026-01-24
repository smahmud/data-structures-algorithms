"""
Permutation in String - LeetCode 567 (Medium)

Problem Statement:
Given two strings s1 and s2, return true if s2 contains a permutation of s1.
In other words, return true if one of s1's permutations is the substring of s2.

Example 1:
Input: s1 = "ab", s2 = "eidbaooo"
Output: true
Explanation: s2 contains one permutation of s1 ("ba").

Example 2:
Input: s1 = "ab", s2 = "eidboaoo"
Output: false

Example 3:
Input: s1 = "adc", s2 = "dcda"
Output: true

This problem demonstrates fixed-size sliding window with character frequency matching.
The key insight is that a permutation has the same character frequencies as the original string.
"""

from typing import Dict
from collections import Counter, defaultdict
from patterns.sliding_window.templates import fixed_window_template_advanced


class PermutationInString:
    """
    Complete implementation of Permutation in String problem.
    
    This class demonstrates fixed-size sliding window with character frequency
    matching, showing how to efficiently check for anagram patterns.
    
    Problem Classification:
    - Pattern: Fixed-size sliding window with frequency matching
    - Difficulty: Medium
    - Time Complexity: O(n) with sliding window, O(n*m*log(m)) brute force
    - Space Complexity: O(m) where m is length of s1
    - Keywords: permutation, anagram, character frequency, substring matching
    """
    
    @staticmethod
    def brute_force_solution(s1: str, s2: str) -> bool:
        """
        Brute force approach: Check all substrings of length len(s1).
        
        This approach examines every possible substring of s2 with length
        equal to s1, and checks if it's a permutation by sorting characters.
        
        Algorithm:
        1. For each possible starting position i in s2
        2. Extract substring of length len(s1) starting at i
        3. Check if sorted(substring) == sorted(s1)
        4. If match found, return True
        5. If no match found after checking all positions, return False
        
        Args:
            s1: Pattern string to find permutation of
            s2: Text string to search in
            
        Returns:
            True if s2 contains a permutation of s1, False otherwise
            
        Time Complexity: O(n*m*log(m)) where n=len(s2), m=len(s1)
        Space Complexity: O(m) for sorting operations
        
        Example Walkthrough:
        s1 = "ab", s2 = "eidbaooo"
        
        Position 0: "ei" -> sorted("ei") = "ei" ≠ sorted("ab") = "ab"
        Position 1: "id" -> sorted("id") = "di" ≠ "ab"
        Position 2: "db" -> sorted("db") = "bd" ≠ "ab"
        Position 3: "ba" -> sorted("ba") = "ab" = "ab" ✓
        
        Found match at position 3, return True
        """
        if len(s1) > len(s2):
            return False
        
        s1_sorted = sorted(s1)
        
        # Check all possible substrings of length len(s1)
        for i in range(len(s2) - len(s1) + 1):
            substring = s2[i:i + len(s1)]
            if sorted(substring) == s1_sorted:
                return True
        
        return False
    
    @staticmethod
    def sliding_window_solution_counter(s1: str, s2: str) -> bool:
        """
        Optimized sliding window approach using Counter: O(n) time complexity.
        
        This uses character frequency counting with a sliding window of fixed
        size equal to len(s1). We maintain frequency counts and compare them.
        
        Algorithm:
        1. Create frequency count of s1
        2. Initialize sliding window of size len(s1) in s2
        3. For each window position:
           a. Compare window frequency with s1 frequency
           b. If match, return True
           c. Slide window: remove leftmost char, add rightmost char
        4. Return False if no match found
        
        Args:
            s1: Pattern string to find permutation of
            s2: Text string to search in
            
        Returns:
            True if s2 contains a permutation of s1, False otherwise
            
        Time Complexity: O(n) where n = len(s2)
        Space Complexity: O(m) where m = len(s1)
        
        Step-by-Step Walkthrough:
        s1 = "ab", s2 = "eidbaooo"
        s1_freq = {'a': 1, 'b': 1}
        
        Initial window [0:2]: "ei"
        window_freq = {'e': 1, 'i': 1} ≠ s1_freq
        
        Slide to [1:3]: "id"
        Remove 'e', add 'd': window_freq = {'i': 1, 'd': 1} ≠ s1_freq
        
        Slide to [2:4]: "db"
        Remove 'i', add 'b': window_freq = {'d': 1, 'b': 1} ≠ s1_freq
        
        Slide to [3:5]: "ba"
        Remove 'd', add 'a': window_freq = {'b': 1, 'a': 1} = s1_freq ✓
        
        Found match, return True
        """
        if len(s1) > len(s2):
            return False
        
        s1_freq = Counter(s1)
        window_size = len(s1)
        
        # Initialize window frequency for first window
        window_freq = Counter(s2[:window_size])
        
        # Check first window
        if window_freq == s1_freq:
            return True
        
        # Slide the window through the rest of s2
        for i in range(window_size, len(s2)):
            # Add new character entering the window
            window_freq[s2[i]] += 1
            
            # Remove character leaving the window
            left_char = s2[i - window_size]
            window_freq[left_char] -= 1
            if window_freq[left_char] == 0:
                del window_freq[left_char]
            
            # Check if current window matches s1 frequency
            if window_freq == s1_freq:
                return True
        
        return False
    
    @staticmethod
    def sliding_window_solution_array(s1: str, s2: str) -> bool:
        """
        Optimized sliding window using array for frequency counting.
        
        This approach uses a fixed-size array (26 for lowercase letters)
        instead of a hash map for potentially better performance.
        
        Args:
            s1: Pattern string to find permutation of
            s2: Text string to search in
            
        Returns:
            True if s2 contains a permutation of s1, False otherwise
            
        Time Complexity: O(n) where n = len(s2)
        Space Complexity: O(1) - fixed size array of 26
        """
        if len(s1) > len(s2):
            return False
        
        # Use arrays for frequency counting (assuming lowercase letters)
        s1_freq = [0] * 26
        window_freq = [0] * 26
        
        # Count frequencies in s1 and first window of s2
        for i in range(len(s1)):
            s1_freq[ord(s1[i]) - ord('a')] += 1
            window_freq[ord(s2[i]) - ord('a')] += 1
        
        # Check first window
        if s1_freq == window_freq:
            return True
        
        # Slide the window
        for i in range(len(s1), len(s2)):
            # Add new character
            window_freq[ord(s2[i]) - ord('a')] += 1
            
            # Remove old character
            window_freq[ord(s2[i - len(s1)]) - ord('a')] -= 1
            
            # Check if frequencies match
            if s1_freq == window_freq:
                return True
        
        return False
    
    @staticmethod
    def sliding_window_with_details(s1: str, s2: str) -> dict:
        """
        Enhanced version that returns detailed information about the solution.
        
        Args:
            s1: Pattern string to find permutation of
            s2: Text string to search in
            
        Returns:
            Dictionary with solution details including match position
        """
        if len(s1) > len(s2):
            return {'found': False, 'position': -1, 'matched_substring': '', 'permutation_of': s1}
        
        s1_freq = Counter(s1)
        window_size = len(s1)
        window_freq = Counter(s2[:window_size])
        
        # Check first window
        if window_freq == s1_freq:
            return {
                'found': True,
                'position': 0,
                'matched_substring': s2[:window_size],
                'permutation_of': s1
            }
        
        # Slide the window
        for i in range(window_size, len(s2)):
            # Update window frequency
            window_freq[s2[i]] += 1
            left_char = s2[i - window_size]
            window_freq[left_char] -= 1
            if window_freq[left_char] == 0:
                del window_freq[left_char]
            
            # Check for match
            if window_freq == s1_freq:
                start_pos = i - window_size + 1
                return {
                    'found': True,
                    'position': start_pos,
                    'matched_substring': s2[start_pos:i + 1],
                    'permutation_of': s1
                }
        
        return {'found': False, 'position': -1, 'matched_substring': '', 'permutation_of': s1}
    
    @classmethod
    def solve(cls, s1: str, s2: str) -> bool:
        """
        Main solution method using the optimized sliding window approach.
        
        Args:
            s1: Pattern string to find permutation of
            s2: Text string to search in
            
        Returns:
            True if s2 contains a permutation of s1, False otherwise
        """
        return cls.sliding_window_solution_counter(s1, s2)
    
    @classmethod
    def compare_solutions(cls, s1: str, s2: str) -> dict:
        """
        Compare all solution approaches for educational purposes.
        
        Args:
            s1: Pattern string to find permutation of
            s2: Text string to search in
            
        Returns:
            Dictionary with results from all approaches and performance comparison
        """
        import time
        
        results = {}
        
        # Test brute force approach
        start_time = time.time()
        brute_force_result = cls.brute_force_solution(s1, s2)
        brute_force_time = time.time() - start_time
        results['brute_force'] = {
            'result': brute_force_result,
            'time': brute_force_time,
            'complexity': 'O(n*m*log(m))'
        }
        
        # Test sliding window with Counter
        start_time = time.time()
        sliding_window_counter_result = cls.sliding_window_solution_counter(s1, s2)
        sliding_window_counter_time = time.time() - start_time
        results['sliding_window_counter'] = {
            'result': sliding_window_counter_result,
            'time': sliding_window_counter_time,
            'complexity': 'O(n)'
        }
        
        # Test sliding window with array
        start_time = time.time()
        sliding_window_array_result = cls.sliding_window_solution_array(s1, s2)
        sliding_window_array_time = time.time() - start_time
        results['sliding_window_array'] = {
            'result': sliding_window_array_result,
            'time': sliding_window_array_time,
            'complexity': 'O(n)'
        }
        
        # Verify all solutions produce the same result
        results['all_match'] = (
            brute_force_result == sliding_window_counter_result == sliding_window_array_result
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
            'title': 'Permutation in String',
            'leetcode_number': 567,
            'difficulty': 'Medium',
            'pattern': 'Fixed-size sliding window with frequency matching',
            'time_complexity': 'O(n)',
            'space_complexity': 'O(m)',
            'key_concepts': [
                'Fixed window size',
                'Character frequency matching',
                'Anagram/permutation detection',
                'Efficient frequency comparison'
            ],
            'learning_objectives': [
                'Master frequency-based pattern matching',
                'Understand anagram detection techniques',
                'Learn efficient frequency comparison methods',
                'Practice fixed window with complex conditions'
            ],
            'related_problems': [
                'Find All Anagrams in a String',
                'Minimum Window Substring',
                'Longest Repeating Character Replacement'
            ],
            'problem_indicators': [
                'Permutation/anagram detection',
                'Character frequency matching',
                'Fixed-size pattern matching',
                'Substring with same character counts'
            ]
        }


def demonstrate_solution():
    """
    Demonstrate the Permutation in String solution with examples.
    """
    print("=== Permutation in String - LeetCode 567 ===")
    print()
    
    # Test cases
    test_cases = [
        {
            's1': "ab",
            's2': "eidbaooo",
            'expected': True,
            'description': 'Standard example with permutation found'
        },
        {
            's1': "ab",
            's2': "eidboaoo",
            'expected': False,
            'description': 'No permutation found'
        },
        {
            's1': "adc",
            's2': "dcda",
            'expected': True,
            'description': 'Permutation at the beginning'
        },
        {
            's1': "hello",
            's2': "ooolleoooleh",
            'expected': False,
            'description': 'Complex case with no match'
        },
        {
            's1': "abc",
            's2': "baxyzabc",
            'expected': True,
            'description': 'Exact match at the end'
        },
        {
            's1': "a",
            's2': "ab",
            'expected': True,
            'description': 'Single character match'
        }
    ]
    
    solver = PermutationInString()
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"Test Case {i}: {test_case['description']}")
        print(f"Input: s1 = \"{test_case['s1']}\", s2 = \"{test_case['s2']}\"")
        print(f"Expected: {test_case['expected']}")
        
        # Get solution
        result = solver.solve(test_case['s1'], test_case['s2'])
        print(f"Result: {result}")
        
        # Get detailed solution
        details = solver.sliding_window_with_details(test_case['s1'], test_case['s2'])
        if details['found']:
            print(f"Permutation found: \"{details['matched_substring']}\" "
                  f"at position {details['position']}")
        else:
            print("No permutation found")
        
        # Verify correctness
        is_correct = result == test_case['expected']
        print(f"✓ Correct" if is_correct else f"✗ Incorrect")
        
        # Show comparison for first test case
        if i == 1:
            print("\\n--- Solution Comparison ---")
            comparison = solver.compare_solutions(test_case['s1'], test_case['s2'])
            
            for approach, data in comparison.items():
                if approach != 'all_match':
                    print(f"{approach.replace('_', ' ').title()}: {data['result']} "
                          f"({data['complexity']}) - {data['time']:.6f}s")
            
            print(f"All solutions match: {'✓' if comparison['all_match'] else '✗'}")
        
        print("-" * 50)
        print()


if __name__ == "__main__":
    demonstrate_solution()