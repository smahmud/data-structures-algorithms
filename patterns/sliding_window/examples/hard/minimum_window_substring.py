"""
Minimum Window Substring - LeetCode 76 (Hard)

Problem Statement:
Given two strings s and t of lengths m and n respectively, return the minimum window 
substring of s such that every character in t (including duplicates) is included in the window. 
If there is no such window, return the empty string "".

The testcases will be generated such that the answer is unique.

Example 1:
Input: s = "ADOBECODEBANC", t = "ABC"
Output: "BANC"
Explanation: The minimum window substring "BANC" includes 'A', 'B', and 'C' from string t.

Example 2:
Input: s = "a", t = "a"
Output: "a"
Explanation: The entire string s is the minimum window.

Example 3:
Input: s = "a", t = "aa"
Output: ""
Explanation: Both 'a's from t must be included in the window.
Since the largest window of s only has one 'a', return empty string.

This is one of the most challenging sliding window problems, requiring advanced
variable-size window management with complex condition tracking.
"""

from typing import Dict
from collections import defaultdict, Counter
from patterns.sliding_window.templates import variable_window_template_advanced


class MinimumWindowSubstring:
    """
    Complete implementation of Minimum Window Substring problem.
    
    This class demonstrates the most advanced sliding window pattern with
    complex condition tracking, frequency matching, and minimum optimization.
    
    Problem Classification:
    - Pattern: Variable-size sliding window with complex condition matching
    - Difficulty: Hard
    - Time Complexity: O(m + n) with sliding window, O(m * n²) brute force
    - Space Complexity: O(m + n) for frequency maps
    - Keywords: minimum window, contains all characters, frequency matching
    """
    
    @staticmethod
    def brute_force_solution(s: str, t: str) -> str:
        """
        Brute force approach: Check all possible substrings.
        
        This approach examines every possible substring of s to find the
        shortest one that contains all characters of t with required frequencies.
        
        Algorithm:
        1. For each starting position i in s
        2. For each ending position j from i to end of s
        3. Check if substring s[i:j+1] contains all characters of t
        4. If valid and shorter than current minimum, update result
        5. Return shortest valid substring found
        
        Args:
            s: Source string to search in
            t: Target string with required characters
            
        Returns:
            Minimum window substring, or empty string if none exists
            
        Time Complexity: O(m * n²) where m=len(s), n=len(t)
        Space Complexity: O(n) for character frequency tracking
        
        Example Walkthrough:
        s = "ADOBECODEBANC", t = "ABC"
        t_freq = {'A': 1, 'B': 1, 'C': 1}
        
        Check all substrings:
        "A" -> missing B, C
        "AD" -> missing B, C
        "ADO" -> missing B, C
        ...
        "ADOBEC" -> has A, B, C ✓ (length = 6)
        ...
        "BANC" -> has A, B, C ✓ (length = 4) <- Minimum
        
        Result: "BANC"
        """
        if not s or not t:
            return ""
        
        t_freq = Counter(t)
        min_len = float('inf')
        min_window = ""
        
        # Try all possible starting positions
        for i in range(len(s)):
            window_freq = defaultdict(int)
            
            # Try all possible ending positions from current start
            for j in range(i, len(s)):
                # Add current character to window
                window_freq[s[j]] += 1
                
                # Check if current window contains all required characters
                if MinimumWindowSubstring._contains_all_chars(window_freq, t_freq):
                    if j - i + 1 < min_len:
                        min_len = j - i + 1
                        min_window = s[i:j + 1]
                    break  # Found valid window, no need to extend further
        
        return min_window
    
    @staticmethod
    def _contains_all_chars(window_freq: Dict[str, int], target_freq: Dict[str, int]) -> bool:
        """Helper method to check if window contains all required characters."""
        for char, count in target_freq.items():
            if window_freq[char] < count:
                return False
        return True
    
    @staticmethod
    def sliding_window_solution(s: str, t: str) -> str:
        """
        Optimized sliding window approach: O(m + n) time complexity.
        
        This uses the classic minimum window sliding pattern:
        1. Expand window until all characters are included
        2. Contract window while maintaining validity to find minimum
        3. Continue expanding and contracting to find global minimum
        
        Algorithm:
        1. Create frequency map for target string t
        2. Use two pointers (left, right) for window boundaries
        3. Expand right until window contains all required characters
        4. Contract left while window remains valid, tracking minimum
        5. Continue until right reaches end of string
        
        Args:
            s: Source string to search in
            t: Target string with required characters
            
        Returns:
            Minimum window substring, or empty string if none exists
            
        Time Complexity: O(m + n) where m=len(s), n=len(t)
        Space Complexity: O(m + n) for frequency maps
        
        Step-by-Step Walkthrough:
        s = "ADOBECODEBANC", t = "ABC"
        t_freq = {'A': 1, 'B': 1, 'C': 1}
        required = 3 (distinct characters needed)
        
        Initial: left=0, right=0, formed=0, min_len=∞
        
        Expand phase:
        right=0: 'A' -> window_freq={'A':1}, formed=1
        right=1: 'D' -> window_freq={'A':1,'D':1}, formed=1
        right=2: 'O' -> window_freq={'A':1,'D':1,'O':1}, formed=1
        right=3: 'B' -> window_freq={'A':1,'D':1,'O':1,'B':1}, formed=2
        right=4: 'E' -> window_freq={'A':1,'D':1,'O':1,'B':1,'E':1}, formed=2
        right=5: 'C' -> window_freq={'A':1,'D':1,'O':1,'B':1,'E':1,'C':1}, formed=3
        
        Now formed=required, start contracting:
        Contract left=0: Remove 'A', formed=2, window invalid
        Continue expanding...
        
        Eventually find "BANC" as minimum window.
        """
        if not s or not t:
            return ""
        
        # Frequency map for target string
        t_freq = Counter(t)
        required = len(t_freq)  # Number of unique characters in t
        
        # Sliding window variables
        left = 0
        formed = 0  # Number of unique chars in window with desired frequency
        window_freq = defaultdict(int)
        
        # Result tracking
        min_len = float('inf')
        min_left = 0
        min_right = 0
        
        # Expand window with right pointer
        for right in range(len(s)):
            # Add character from right to window
            char = s[right]
            window_freq[char] += 1
            
            # Check if frequency of current character matches desired count
            if char in t_freq and window_freq[char] == t_freq[char]:
                formed += 1
            
            # Contract window while it's valid
            while left <= right and formed == required:
                # Update minimum window if current is smaller
                if right - left + 1 < min_len:
                    min_len = right - left + 1
                    min_left = left
                    min_right = right
                
                # Remove character from left of window
                left_char = s[left]
                window_freq[left_char] -= 1
                
                # Check if removing this character breaks the condition
                if left_char in t_freq and window_freq[left_char] < t_freq[left_char]:
                    formed -= 1
                
                left += 1
        
        # Return minimum window or empty string if none found
        return "" if min_len == float('inf') else s[min_left:min_right + 1]
    
    @staticmethod
    def sliding_window_optimized(s: str, t: str) -> str:
        """
        Further optimized version that only considers relevant characters.
        
        This optimization filters the source string to only include characters
        that appear in the target string, reducing the search space.
        
        Args:
            s: Source string to search in
            t: Target string with required characters
            
        Returns:
            Minimum window substring, or empty string if none exists
            
        Time Complexity: O(m + n) where m=len(s), n=len(t)
        Space Complexity: O(m + n) for frequency maps and filtered string
        """
        if not s or not t:
            return ""
        
        t_freq = Counter(t)
        
        # Filter s to only include characters in t
        filtered_s = []
        for i, char in enumerate(s):
            if char in t_freq:
                filtered_s.append((i, char))
        
        if not filtered_s:
            return ""
        
        required = len(t_freq)
        left = 0
        formed = 0
        window_freq = defaultdict(int)
        
        min_len = float('inf')
        min_left = 0
        min_right = 0
        
        # Use filtered string for sliding window
        for right in range(len(filtered_s)):
            char = filtered_s[right][1]
            window_freq[char] += 1
            
            if window_freq[char] == t_freq[char]:
                formed += 1
            
            while left <= right and formed == required:
                # Get actual indices in original string
                actual_left = filtered_s[left][0]
                actual_right = filtered_s[right][0]
                
                if actual_right - actual_left + 1 < min_len:
                    min_len = actual_right - actual_left + 1
                    min_left = actual_left
                    min_right = actual_right
                
                left_char = filtered_s[left][1]
                window_freq[left_char] -= 1
                
                if window_freq[left_char] < t_freq[left_char]:
                    formed -= 1
                
                left += 1
        
        return "" if min_len == float('inf') else s[min_left:min_right + 1]
    
    @staticmethod
    def sliding_window_with_details(s: str, t: str) -> dict:
        """
        Enhanced version that returns detailed information about the solution.
        
        Args:
            s: Source string to search in
            t: Target string with required characters
            
        Returns:
            Dictionary with solution details
        """
        if not s or not t:
            return {
                'window': '',
                'start_index': -1,
                'end_index': -1,
                'length': 0,
                'target_chars': t,
                'found': False
            }
        
        t_freq = Counter(t)
        required = len(t_freq)
        
        left = 0
        formed = 0
        window_freq = defaultdict(int)
        
        min_len = float('inf')
        min_left = 0
        min_right = 0
        
        for right in range(len(s)):
            char = s[right]
            window_freq[char] += 1
            
            if char in t_freq and window_freq[char] == t_freq[char]:
                formed += 1
            
            while left <= right and formed == required:
                if right - left + 1 < min_len:
                    min_len = right - left + 1
                    min_left = left
                    min_right = right
                
                left_char = s[left]
                window_freq[left_char] -= 1
                
                if left_char in t_freq and window_freq[left_char] < t_freq[left_char]:
                    formed -= 1
                
                left += 1
        
        if min_len == float('inf'):
            return {
                'window': '',
                'start_index': -1,
                'end_index': -1,
                'length': 0,
                'target_chars': t,
                'found': False
            }
        
        return {
            'window': s[min_left:min_right + 1],
            'start_index': min_left,
            'end_index': min_right,
            'length': min_len,
            'target_chars': t,
            'found': True
        }
    
    @classmethod
    def solve(cls, s: str, t: str) -> str:
        """
        Main solution method using the optimized sliding window approach.
        
        Args:
            s: Source string to search in
            t: Target string with required characters
            
        Returns:
            Minimum window substring, or empty string if none exists
        """
        return cls.sliding_window_solution(s, t)
    
    @classmethod
    def compare_solutions(cls, s: str, t: str) -> dict:
        """
        Compare all solution approaches for educational purposes.
        
        Args:
            s: Source string to search in
            t: Target string with required characters
            
        Returns:
            Dictionary with results from all approaches and performance comparison
        """
        import time
        
        results = {}
        
        # Test brute force approach (only for small inputs due to complexity)
        if len(s) <= 100:  # Avoid timeout on large inputs
            start_time = time.time()
            brute_force_result = cls.brute_force_solution(s, t)
            brute_force_time = time.time() - start_time
            results['brute_force'] = {
                'result': brute_force_result,
                'time': brute_force_time,
                'complexity': 'O(m*n²)'
            }
        
        # Test sliding window approach
        start_time = time.time()
        sliding_window_result = cls.sliding_window_solution(s, t)
        sliding_window_time = time.time() - start_time
        results['sliding_window'] = {
            'result': sliding_window_result,
            'time': sliding_window_time,
            'complexity': 'O(m+n)'
        }
        
        # Test optimized sliding window approach
        start_time = time.time()
        optimized_result = cls.sliding_window_optimized(s, t)
        optimized_time = time.time() - start_time
        results['sliding_window_optimized'] = {
            'result': optimized_result,
            'time': optimized_time,
            'complexity': 'O(m+n)'
        }
        
        # Verify all solutions produce the same result
        all_results = [result['result'] for result in results.values()]
        results['all_match'] = len(set(all_results)) == 1
        
        return results
    
    @staticmethod
    def get_problem_info() -> dict:
        """
        Get comprehensive information about this problem.
        
        Returns:
            Dictionary with problem metadata and learning objectives
        """
        return {
            'title': 'Minimum Window Substring',
            'leetcode_number': 76,
            'difficulty': 'Hard',
            'pattern': 'Variable-size sliding window with complex condition matching',
            'time_complexity': 'O(m + n)',
            'space_complexity': 'O(m + n)',
            'key_concepts': [
                'Minimum window optimization',
                'Complex condition tracking',
                'Character frequency matching',
                'Advanced two-pointer technique'
            ],
            'learning_objectives': [
                'Master the most complex sliding window pattern',
                'Understand minimum window optimization',
                'Learn advanced condition tracking techniques',
                'Practice complex frequency matching logic'
            ],
            'related_problems': [
                'Permutation in String',
                'Find All Anagrams in a String',
                'Substring with Concatenation of All Words'
            ],
            'problem_indicators': [
                'Minimum window containing all characters',
                'Complex character frequency requirements',
                'Optimization with multiple constraints',
                'Advanced pattern matching'
            ]
        }


def demonstrate_solution():
    """
    Demonstrate the Minimum Window Substring solution with examples.
    """
    print("=== Minimum Window Substring - LeetCode 76 ===")
    print()
    
    # Test cases
    test_cases = [
        {
            's': "ADOBECODEBANC",
            't': "ABC",
            'expected': "BANC",
            'description': 'Standard example from problem statement'
        },
        {
            's': "a",
            't': "a",
            'expected': "a",
            'description': 'Single character match'
        },
        {
            's': "a",
            't': "aa",
            'expected': "",
            'description': 'Impossible case - not enough characters'
        },
        {
            's': "ab",
            't': "b",
            'expected': "b",
            'description': 'Simple case with single target character'
        },
        {
            's': "bba",
            't': "ab",
            'expected': "ba",
            'description': 'Multiple occurrences of characters'
        }
    ]
    
    solver = MinimumWindowSubstring()
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"Test Case {i}: {test_case['description']}")
        print(f"Input: s = \"{test_case['s']}\", t = \"{test_case['t']}\"")
        print(f"Expected: \"{test_case['expected']}\"")
        
        # Get solution
        result = solver.solve(test_case['s'], test_case['t'])
        print(f"Result: \"{result}\"")
        
        # Get detailed solution
        details = solver.sliding_window_with_details(test_case['s'], test_case['t'])
        if details['found']:
            print(f"Minimum window: \"{details['window']}\" "
                  f"at indices [{details['start_index']}, {details['end_index']}] "
                  f"(length: {details['length']})")
        else:
            print("No valid window found")
        
        # Verify correctness
        is_correct = result == test_case['expected']
        print(f"✓ Correct" if is_correct else f"✗ Incorrect")
        
        print("-" * 50)
        print()


if __name__ == "__main__":
    demonstrate_solution()