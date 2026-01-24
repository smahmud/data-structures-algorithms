"""
Longest Subarray with Sum Equal to K (Easy)

Problem Statement:
Given an array of positive integers and a target sum k, find the length of the
longest contiguous subarray whose sum equals k.

Example 1:
Input: nums = [1, 2, 3, 4, 5], k = 9
Output: 2
Explanation: The subarray [4, 5] has sum = 9 and length = 2

Example 2:
Input: nums = [1, 1, 1, 1, 1], k = 3
Output: 3
Explanation: The subarray [1, 1, 1] has sum = 3 and length = 3

Example 3:
Input: nums = [1, 2, 1, 2, 1], k = 4
Output: 4
Explanation: The subarray [1, 2, 1] or [2, 1, 2] has sum = 4 and length = 3
Actually, [1, 2, 1] has sum = 4 and length = 3

This problem introduces the variable-size sliding window pattern where the
window size changes based on the current sum compared to the target.
"""

from typing import List
from patterns.sliding_window.templates import variable_window_template_basic


class LongestSubarraySumK:
    """
    Complete implementation of Longest Subarray with Sum Equal to K problem.
    
    This class demonstrates the variable-size sliding window pattern where
    we expand the window when the sum is less than target and contract
    when the sum exceeds the target.
    
    Problem Classification:
    - Pattern: Variable-size sliding window
    - Difficulty: Easy
    - Time Complexity: O(n) with sliding window, O(n²) brute force
    - Space Complexity: O(1)
    - Keywords: longest subarray, sum equals k, variable size, contiguous
    """
    
    @staticmethod
    def brute_force_solution(nums: List[int], k: int) -> int:
        """
        Brute force approach: Check all possible subarrays.
        
        This approach examines every possible subarray to find those with
        sum equal to k, then returns the length of the longest one.
        
        Algorithm:
        1. For each starting position i (0 to n-1)
        2. For each ending position j (i to n-1)
        3. Calculate sum of subarray from i to j
        4. If sum equals k, update max_length
        5. Return max_length
        
        Args:
            nums: Array of positive integers
            k: Target sum
            
        Returns:
            Length of longest subarray with sum equal to k
            
        Time Complexity: O(n²) - nested loops over all subarray positions
        Space Complexity: O(1) - only using variables for tracking
        
        Example Walkthrough:
        nums = [1, 2, 3, 4, 5], k = 9
        
        Starting at index 0:
        [1] -> sum = 1 ≠ 9
        [1, 2] -> sum = 3 ≠ 9
        [1, 2, 3] -> sum = 6 ≠ 9
        [1, 2, 3, 4] -> sum = 10 ≠ 9
        [1, 2, 3, 4, 5] -> sum = 15 ≠ 9
        
        Starting at index 1:
        [2] -> sum = 2 ≠ 9
        [2, 3] -> sum = 5 ≠ 9
        [2, 3, 4] -> sum = 9 = 9 ✓ (length = 3)
        [2, 3, 4, 5] -> sum = 14 ≠ 9
        
        Starting at index 2:
        [3] -> sum = 3 ≠ 9
        [3, 4] -> sum = 7 ≠ 9
        [3, 4, 5] -> sum = 12 ≠ 9
        
        Starting at index 3:
        [4] -> sum = 4 ≠ 9
        [4, 5] -> sum = 9 = 9 ✓ (length = 2)
        
        Starting at index 4:
        [5] -> sum = 5 ≠ 9
        
        Maximum length = 3
        """
        if not nums or k <= 0:
            return 0
        
        max_length = 0
        
        # Try all possible starting positions
        for i in range(len(nums)):
            current_sum = 0
            
            # Try all possible ending positions from current start
            for j in range(i, len(nums)):
                current_sum += nums[j]
                
                # Check if current subarray sum equals target
                if current_sum == k:
                    max_length = max(max_length, j - i + 1)
                elif current_sum > k:
                    # Since all numbers are positive, no point continuing
                    break
        
        return max_length
    
    @staticmethod
    def sliding_window_solution(nums: List[int], k: int) -> int:
        """
        Optimized sliding window approach: O(n) time complexity.
        
        This uses the two-pointer technique where we maintain a window
        and adjust its size based on the current sum:
        - Expand window (move right pointer) when sum < k
        - Contract window (move left pointer) when sum > k
        - Update result when sum == k
        
        Algorithm:
        1. Initialize left = 0, right = 0, current_sum = 0, max_length = 0
        2. While right < len(nums):
           a. Add nums[right] to current_sum
           b. While current_sum > k: subtract nums[left] and increment left
           c. If current_sum == k: update max_length
           d. Increment right
        3. Return max_length
        
        Args:
            nums: Array of positive integers
            k: Target sum
            
        Returns:
            Length of longest subarray with sum equal to k
            
        Time Complexity: O(n) - each element visited at most twice
        Space Complexity: O(1) - only using pointer variables
        
        Step-by-Step Walkthrough:
        nums = [1, 2, 3, 4, 5], k = 9
        
        Initial: left=0, right=0, sum=0, max_len=0
        
        Step 1: right=0, add nums[0]=1
        sum=1, sum < k, max_len=0
        
        Step 2: right=1, add nums[1]=2
        sum=3, sum < k, max_len=0
        
        Step 3: right=2, add nums[2]=3
        sum=6, sum < k, max_len=0
        
        Step 4: right=3, add nums[3]=4
        sum=10, sum > k, contract window
        sum=10-1=9, left=1, sum == k, max_len=3 (window: [2,3,4])
        
        Step 5: right=4, add nums[4]=5
        sum=14, sum > k, contract window
        sum=14-2=12, left=2, sum > k, contract again
        sum=12-3=9, left=3, sum == k, max_len=max(3,2)=3
        
        Result: max_len = 3
        """
        if not nums or k <= 0:
            return 0
        
        left = 0
        current_sum = 0
        max_length = 0
        
        # Expand window with right pointer
        for right in range(len(nums)):
            # Add current element to window
            current_sum += nums[right]
            
            # Contract window while sum exceeds target
            while current_sum > k and left <= right:
                current_sum -= nums[left]
                left += 1
            
            # Check if current window sum equals target
            if current_sum == k:
                max_length = max(max_length, right - left + 1)
        
        return max_length
    
    @staticmethod
    def sliding_window_with_details(nums: List[int], k: int) -> dict:
        """
        Enhanced version that returns detailed information about the solution.
        
        Args:
            nums: Array of positive integers
            k: Target sum
            
        Returns:
            Dictionary with solution details including the actual subarray
        """
        if not nums or k <= 0:
            return {'length': 0, 'subarray': [], 'start_index': -1, 'end_index': -1}
        
        left = 0
        current_sum = 0
        max_length = 0
        best_start = -1
        best_end = -1
        
        for right in range(len(nums)):
            current_sum += nums[right]
            
            while current_sum > k and left <= right:
                current_sum -= nums[left]
                left += 1
            
            if current_sum == k and right - left + 1 > max_length:
                max_length = right - left + 1
                best_start = left
                best_end = right
        
        result_subarray = nums[best_start:best_end + 1] if best_start != -1 else []
        
        return {
            'length': max_length,
            'subarray': result_subarray,
            'start_index': best_start,
            'end_index': best_end
        }
    
    @classmethod
    def solve(cls, nums: List[int], k: int) -> int:
        """
        Main solution method using the optimized sliding window approach.
        
        Args:
            nums: Array of positive integers
            k: Target sum
            
        Returns:
            Length of longest subarray with sum equal to k
        """
        return cls.sliding_window_solution(nums, k)
    
    @classmethod
    def compare_solutions(cls, nums: List[int], k: int) -> dict:
        """
        Compare solution approaches for educational purposes.
        
        Args:
            nums: Array of positive integers
            k: Target sum
            
        Returns:
            Dictionary with results from both approaches and performance comparison
        """
        import time
        
        results = {}
        
        # Test brute force approach
        start_time = time.time()
        brute_force_result = cls.brute_force_solution(nums, k)
        brute_force_time = time.time() - start_time
        results['brute_force'] = {
            'result': brute_force_result,
            'time': brute_force_time,
            'complexity': 'O(n²)'
        }
        
        # Test sliding window approach
        start_time = time.time()
        sliding_window_result = cls.sliding_window_solution(nums, k)
        sliding_window_time = time.time() - start_time
        results['sliding_window'] = {
            'result': sliding_window_result,
            'time': sliding_window_time,
            'complexity': 'O(n)'
        }
        
        # Verify results match
        results['all_match'] = brute_force_result == sliding_window_result
        
        return results
    
    @staticmethod
    def get_problem_info() -> dict:
        """
        Get comprehensive information about this problem.
        
        Returns:
            Dictionary with problem metadata and learning objectives
        """
        return {
            'title': 'Longest Subarray with Sum Equal to K',
            'difficulty': 'Easy',
            'pattern': 'Variable-size sliding window',
            'time_complexity': 'O(n)',
            'space_complexity': 'O(1)',
            'key_concepts': [
                'Variable window size',
                'Two-pointer technique',
                'Window expansion and contraction',
                'Target sum matching'
            ],
            'learning_objectives': [
                'Understand variable-size sliding window',
                'Learn expand/contract decision logic',
                'Practice two-pointer technique',
                'Master sum-based window conditions'
            ],
            'related_problems': [
                'Minimum Size Subarray Sum',
                'Subarray Sum Equals K',
                'Maximum Size Subarray Sum Equals k'
            ],
            'problem_indicators': [
                'Longest subarray with specific sum',
                'Variable window size needed',
                'Target value to match',
                'Positive integers only'
            ]
        }


def demonstrate_solution():
    """
    Demonstrate the Longest Subarray Sum K solution with examples.
    """
    print("=== Longest Subarray with Sum Equal to K ===")
    print()
    
    # Test cases
    test_cases = [
        {
            'nums': [1, 2, 3, 4, 5],
            'k': 9,
            'expected': 3,
            'description': 'Standard example with consecutive numbers'
        },
        {
            'nums': [1, 1, 1, 1, 1],
            'k': 3,
            'expected': 3,
            'description': 'All identical elements'
        },
        {
            'nums': [1, 2, 1, 2, 1],
            'k': 4,
            'expected': 3,
            'description': 'Repeating pattern'
        },
        {
            'nums': [1, 4, 4],
            'k': 8,
            'expected': 2,
            'description': 'Simple case with exact match'
        },
        {
            'nums': [1, 2, 3],
            'k': 10,
            'expected': 0,
            'description': 'No subarray with target sum'
        }
    ]
    
    solver = LongestSubarraySumK()
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"Test Case {i}: {test_case['description']}")
        print(f"Input: nums = {test_case['nums']}, k = {test_case['k']}")
        print(f"Expected: {test_case['expected']}")
        
        # Get solution
        result = solver.solve(test_case['nums'], test_case['k'])
        print(f"Result: {result}")
        
        # Get detailed solution
        details = solver.sliding_window_with_details(test_case['nums'], test_case['k'])
        if details['length'] > 0:
            print(f"Longest subarray: {details['subarray']} "
                  f"at indices [{details['start_index']}, {details['end_index']}]")
        else:
            print("No subarray found with target sum")
        
        # Verify correctness
        is_correct = result == test_case['expected']
        print(f"✓ Correct" if is_correct else f"✗ Incorrect")
        
        print("-" * 50)
        print()


if __name__ == "__main__":
    demonstrate_solution()