"""
Fruit Into Baskets - LeetCode 904 (Medium)

Problem Statement:
You are visiting a farm that has a single row of fruit trees arranged from left to right.
The trees are represented by an integer array fruits where fruits[i] is the type of fruit the ith tree produces.

You want to collect as much fruit as possible. However, the owner has some strict rules:
- You only have two baskets, and each basket can only hold a single type of fruit.
- Starting from any tree of your choice, you must pick exactly one fruit from every tree 
  (including the start tree) while moving to the right.
- Once you reach a tree with fruit that cannot fit in your baskets, you must stop.

Given the integer array fruits, return the maximum number of fruits you can collect with this procedure.

Example 1:
Input: fruits = [1,2,1]
Output: 3
Explanation: We can collect [1,2,1].

Example 2:
Input: fruits = [0,1,2,2]
Output: 3
Explanation: We can collect [1,2,2]. If we started at the first tree, we would only collect [0,1].

Example 3:
Input: fruits = [1,2,3,2,2]
Output: 4
Explanation: We can collect [2,3,2,2]. If we started at the first tree, we would only collect [1,2].

This problem is equivalent to finding the longest subarray with at most 2 distinct elements.
It demonstrates variable-size sliding window with frequency tracking and constraint management.
"""

from typing import Dict, List
from collections import defaultdict
from patterns.sliding_window.templates import variable_window_template_with_frequency


class FruitIntoBaskets:
    """
    Complete implementation of Fruit Into Baskets problem.
    
    This class demonstrates variable-size sliding window with frequency tracking
    for problems involving constraints on distinct elements (at most K distinct).
    
    Problem Classification:
    - Pattern: Variable-size sliding window with frequency tracking
    - Difficulty: Medium
    - Time Complexity: O(n) with sliding window, O(n²) brute force
    - Space Complexity: O(1) since at most 3 distinct fruits tracked
    - Keywords: at most 2 distinct, longest subarray, frequency tracking
    """
    
    @staticmethod
    def brute_force_solution(fruits: List[int]) -> int:
        """
        Brute force approach: Check all possible subarrays.
        
        This approach examines every possible contiguous subarray to find
        the longest one with at most 2 distinct fruit types.
        
        Algorithm:
        1. For each starting position i (0 to n-1)
        2. For each ending position j (i to n-1)
        3. Count distinct fruits in subarray from i to j
        4. If distinct count <= 2, update max_length
        5. Return max_length
        
        Args:
            fruits: Array of fruit types (integers)
            
        Returns:
            Maximum number of fruits that can be collected
            
        Time Complexity: O(n²) - nested loops over all subarray positions
        Space Complexity: O(1) - at most 2 distinct fruits to track
        
        Example Walkthrough:
        fruits = [1,2,3,2,2]
        
        Starting at index 0:
        [1] -> 1 distinct ≤ 2 ✓ (length = 1)
        [1,2] -> 2 distinct ≤ 2 ✓ (length = 2)
        [1,2,3] -> 3 distinct > 2 ✗
        
        Starting at index 1:
        [2] -> 1 distinct ≤ 2 ✓ (length = 1)
        [2,3] -> 2 distinct ≤ 2 ✓ (length = 2)
        [2,3,2] -> 2 distinct ≤ 2 ✓ (length = 3)
        [2,3,2,2] -> 2 distinct ≤ 2 ✓ (length = 4) <- Maximum
        
        Starting at index 2:
        [3] -> 1 distinct ≤ 2 ✓ (length = 1)
        [3,2] -> 2 distinct ≤ 2 ✓ (length = 2)
        [3,2,2] -> 2 distinct ≤ 2 ✓ (length = 3)
        
        ... continue ...
        
        Maximum length = 4
        """
        if not fruits:
            return 0
        
        max_length = 0
        
        # Try all possible starting positions
        for i in range(len(fruits)):
            fruit_count = {}
            
            # Try all possible ending positions from current start
            for j in range(i, len(fruits)):
                # Add current fruit to count
                fruit_count[fruits[j]] = fruit_count.get(fruits[j], 0) + 1
                
                # Check if we have at most 2 distinct fruits
                if len(fruit_count) <= 2:
                    max_length = max(max_length, j - i + 1)
                else:
                    # Too many distinct fruits, no point continuing
                    break
        
        return max_length
    
    @staticmethod
    def sliding_window_solution(fruits: List[int]) -> int:
        """
        Optimized sliding window approach: O(n) time complexity.
        
        This uses the two-pointer technique with frequency tracking:
        - Expand window (move right pointer) while distinct count <= 2
        - Contract window (move left pointer) when distinct count > 2
        - Maintain fruit frequency map to track distinct count efficiently
        
        Algorithm:
        1. Initialize left = 0, fruit_freq = {}, max_length = 0
        2. For right in range(len(fruits)):
           a. Add fruits[right] to fruit_freq
           b. While len(fruit_freq) > 2:
              - Remove fruits[left] from fruit_freq
              - Increment left
           c. Update max_length with current window size
        3. Return max_length
        
        Args:
            fruits: Array of fruit types (integers)
            
        Returns:
            Maximum number of fruits that can be collected
            
        Time Complexity: O(n) - each fruit visited at most twice
        Space Complexity: O(1) - at most 3 distinct fruits in map
        
        Step-by-Step Walkthrough:
        fruits = [1,2,3,2,2]
        
        Initial: left=0, fruit_freq={}, max_len=0
        
        Step 1: right=0, fruit=1
        fruit_freq={1: 1}, distinct=1 ≤ 2, max_len=1
        
        Step 2: right=1, fruit=2
        fruit_freq={1: 1, 2: 1}, distinct=2 ≤ 2, max_len=2
        
        Step 3: right=2, fruit=3
        fruit_freq={1: 1, 2: 1, 3: 1}, distinct=3 > 2
        Contract: remove fruits[0]=1, fruit_freq={2: 1, 3: 1}, left=1
        Now distinct=2 ≤ 2, max_len=max(2, 2)=2
        
        Step 4: right=3, fruit=2
        fruit_freq={2: 2, 3: 1}, distinct=2 ≤ 2, max_len=max(2, 3)=3
        
        Step 5: right=4, fruit=2
        fruit_freq={2: 3, 3: 1}, distinct=2 ≤ 2, max_len=max(3, 4)=4
        
        Result: max_len = 4
        """
        if not fruits:
            return 0
        
        left = 0
        fruit_freq = defaultdict(int)
        max_length = 0
        
        # Expand window with right pointer
        for right in range(len(fruits)):
            # Add current fruit to window
            fruit_freq[fruits[right]] += 1
            
            # Contract window while we have too many distinct fruits
            while len(fruit_freq) > 2:
                fruit_freq[fruits[left]] -= 1
                if fruit_freq[fruits[left]] == 0:
                    del fruit_freq[fruits[left]]
                left += 1
            
            # Update maximum length
            max_length = max(max_length, right - left + 1)
        
        return max_length
    
    @staticmethod
    def template_based_solution(fruits: List[int]) -> int:
        """
        Solution using our reusable variable window template.
        
        This demonstrates how to adapt our frequency template for this
        specific problem (at most 2 distinct elements).
        
        Args:
            fruits: Array of fruit types (integers)
            
        Returns:
            Maximum number of fruits using template approach
        """
        if not fruits:
            return 0
        
        # Use our frequency template with k=2 (at most 2 distinct)
        return variable_window_template_with_frequency(fruits, 2)
    
    @staticmethod
    def sliding_window_with_details(fruits: List[int]) -> dict:
        """
        Enhanced version that returns detailed information about the solution.
        
        Args:
            fruits: Array of fruit types (integers)
            
        Returns:
            Dictionary with solution details including the actual subarray
        """
        if not fruits:
            return {'length': 0, 'subarray': [], 'start_index': -1, 'end_index': -1, 'fruit_types': []}
        
        left = 0
        fruit_freq = defaultdict(int)
        max_length = 0
        best_start = 0
        best_end = -1
        
        for right in range(len(fruits)):
            fruit_freq[fruits[right]] += 1
            
            while len(fruit_freq) > 2:
                fruit_freq[fruits[left]] -= 1
                if fruit_freq[fruits[left]] == 0:
                    del fruit_freq[fruits[left]]
                left += 1
            
            if right - left + 1 > max_length:
                max_length = right - left + 1
                best_start = left
                best_end = right
        
        result_subarray = fruits[best_start:best_end + 1] if best_end != -1 else []
        fruit_types = list(set(result_subarray)) if result_subarray else []
        
        return {
            'length': max_length,
            'subarray': result_subarray,
            'start_index': best_start,
            'end_index': best_end,
            'fruit_types': sorted(fruit_types)
        }
    
    @classmethod
    def solve(cls, fruits: List[int]) -> int:
        """
        Main solution method using the optimized sliding window approach.
        
        Args:
            fruits: Array of fruit types (integers)
            
        Returns:
            Maximum number of fruits that can be collected
        """
        return cls.sliding_window_solution(fruits)
    
    @classmethod
    def compare_solutions(cls, fruits: List[int]) -> dict:
        """
        Compare all solution approaches for educational purposes.
        
        Args:
            fruits: Array of fruit types (integers)
            
        Returns:
            Dictionary with results from all approaches and performance comparison
        """
        import time
        
        results = {}
        
        # Test brute force approach
        start_time = time.time()
        brute_force_result = cls.brute_force_solution(fruits)
        brute_force_time = time.time() - start_time
        results['brute_force'] = {
            'result': brute_force_result,
            'time': brute_force_time,
            'complexity': 'O(n²)'
        }
        
        # Test sliding window approach
        start_time = time.time()
        sliding_window_result = cls.sliding_window_solution(fruits)
        sliding_window_time = time.time() - start_time
        results['sliding_window'] = {
            'result': sliding_window_result,
            'time': sliding_window_time,
            'complexity': 'O(n)'
        }
        
        # Test template-based approach
        start_time = time.time()
        template_result = cls.template_based_solution(fruits)
        template_time = time.time() - start_time
        results['template_based'] = {
            'result': template_result,
            'time': template_time,
            'complexity': 'O(n)'
        }
        
        # Verify all solutions produce the same result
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
            'title': 'Fruit Into Baskets',
            'leetcode_number': 904,
            'difficulty': 'Medium',
            'pattern': 'Variable-size sliding window with frequency tracking',
            'time_complexity': 'O(n)',
            'space_complexity': 'O(1)',
            'key_concepts': [
                'At most K distinct elements (K=2)',
                'Variable window size',
                'Frequency tracking with map',
                'Window contraction on constraint violation'
            ],
            'learning_objectives': [
                'Master "at most K distinct" pattern',
                'Understand frequency map management',
                'Practice constraint-based window contraction',
                'Learn real-world problem modeling'
            ],
            'related_problems': [
                'Longest Substring with At Most K Distinct Characters',
                'Longest Substring Without Repeating Characters',
                'Subarrays with K Different Integers'
            ],
            'problem_indicators': [
                'At most 2 distinct elements',
                'Longest contiguous subarray',
                'Constraint on variety/diversity',
                'Collection/selection optimization'
            ]
        }


def demonstrate_solution():
    """
    Demonstrate the Fruit Into Baskets solution with examples.
    """
    print("=== Fruit Into Baskets - LeetCode 904 ===")
    print()
    
    # Test cases
    test_cases = [
        {
            'fruits': [1, 2, 1],
            'expected': 3,
            'description': 'Simple case with 2 fruit types'
        },
        {
            'fruits': [0, 1, 2, 2],
            'expected': 3,
            'description': 'Need to choose optimal starting position'
        },
        {
            'fruits': [1, 2, 3, 2, 2],
            'expected': 4,
            'description': 'Standard example from problem statement'
        },
        {
            'fruits': [3, 3, 3, 1, 2, 1, 1, 2, 3, 3, 4],
            'expected': 5,
            'description': 'Complex case with multiple fruit types'
        },
        {
            'fruits': [1, 1, 1, 1],
            'expected': 4,
            'description': 'All same fruit type'
        },
        {
            'fruits': [1, 2, 3, 4, 5],
            'expected': 2,
            'description': 'All different fruit types'
        }
    ]
    
    solver = FruitIntoBaskets()
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"Test Case {i}: {test_case['description']}")
        print(f"Input: fruits = {test_case['fruits']}")
        print(f"Expected: {test_case['expected']}")
        
        # Get solution
        result = solver.solve(test_case['fruits'])
        print(f"Result: {result}")
        
        # Get detailed solution
        details = solver.sliding_window_with_details(test_case['fruits'])
        if details['length'] > 0:
            print(f"Optimal collection: {details['subarray']} "
                  f"at indices [{details['start_index']}, {details['end_index']}]")
            print(f"Fruit types collected: {details['fruit_types']}")
        
        # Verify correctness
        is_correct = result == test_case['expected']
        print(f"✓ Correct" if is_correct else f"✗ Incorrect")
        
        print("-" * 50)
        print()


if __name__ == "__main__":
    demonstrate_solution()