"""
Minimum Size Subarray Sum (Easy)

Problem Statement:
Given an array of positive integers and a positive integer target, return the
minimal length of a contiguous subarray whose sum is greater than or equal to target.
If there is no such subarray, return 0.

Example 1:
Input: target = 7, nums = [2,3,1,2,4,3]
Output: 2
Explanation: The subarray [4,3] has the minimal length under the problem constraint.

Example 2:
Input: target = 4, nums = [1,4,4]
Output: 1
Explanation: The subarray [4] has the minimal length.

Example 3:
Input: target = 11, nums = [1,1,1,1,1,1,1,1]
Output: 0
Explanation: No subarray sum is >= 11.

This problem demonstrates the "minimum window" variation of sliding window
where we're looking for the shortest subarray that satisfies a condition.
"""

from typing import List
from patterns.sliding_window.templates import variable_window_template_basic


class MinimumSizeSubarraySum:
    """
    Complete implementation of Minimum Size Subarray Sum problem.
    
    This class demonstrates the "minimum window" sliding window pattern where
    we expand the window until we meet the condition, then contract to find
    the minimum size that still satisfies the condition.
    
    Problem Classification:
    - Pattern: Variable-size sliding window (minimum window)
    - Difficulty: Easy
    - Time Complexity: O(n) with sliding window, O(n²) brute force
    - Space Complexity: O(1)
    - Keywords: minimum size, subarray sum >= target, shortest subarray
    """
    
    @staticmethod
    def brute_force_solution(target: int, nums: List[int]) -> int:
        """
        Brute force approach: Check all possible subarrays.
        
        This approach examines every possible subarray to find those with
        sum >= target, then returns the length of the shortest one.
        
        Algorithm:
        1. For each starting position i (0 to n-1)
        2. For each ending position j (i to n-1)
        3. Calculate sum of subarray from i to j
        4. If sum >= target, update min_length
        5. Return min_length (or 0 if no valid subarray found)
        
        Args:
            target: Target sum threshold
            nums: Array of positive integers
            
        Returns:
            Length of shortest subarray with sum >= target, or 0 if none exists
            
        Time Complexity: O(n²) - nested loops over all subarray positions
        Space Complexity: O(1) - only using variables for tracking
        
        Example Walkthrough:
        target = 7, nums = [2,3,1,2,4,3]
        
        Starting at index 0:
        [2] -> sum = 2 < 7
        [2,3] -> sum = 5 < 7
        [2,3,1] -> sum = 6 < 7
        [2,3,1,2] -> sum = 8 >= 7 ✓ (length = 4)
        [2,3,1,2,4] -> sum = 12 >= 7 ✓ (length = 5)
        [2,3,1,2,4,3] -> sum = 15 >= 7 ✓ (length = 6)
        
        Starting at index 1:
        [3] -> sum = 3 < 7
        [3,1] -> sum = 4 < 7
        [3,1,2] -> sum = 6 < 7
        [3,1,2,4] -> sum = 10 >= 7 ✓ (length = 4)
        [3,1,2,4,3] -> sum = 13 >= 7 ✓ (length = 5)
        
        ... continue for all positions ...
        
        Starting at index 4:
        [4] -> sum = 4 < 7
        [4,3] -> sum = 7 >= 7 ✓ (length = 2) <- Minimum!
        
        Minimum length = 2
        """
        if not nums or target <= 0:
            return 0
        
        min_length = float('inf')
        
        # Try all possible starting positions
        for i in range(len(nums)):
            current_sum = 0
            
            # Try all possible ending positions from current start
            for j in range(i, len(nums)):
                current_sum += nums[j]
                
                # Check if current subarray sum meets target
                if current_sum >= target:
                    min_length = min(min_length, j - i + 1)
                    break  # Found valid subarray, no need to extend further
        
        return min_length if min_length != float('inf') else 0
    
    @staticmethod
    def sliding_window_solution(target: int, nums: List[int]) -> int:
        """
        Optimized sliding window approach: O(n) time complexity.
        
        This uses the two-pointer technique for minimum window problems:
        - Expand window (move right pointer) until sum >= target
        - Once condition is met, try to contract window (move left pointer)
          while maintaining sum >= target to find minimum size
        - Continue expanding and contracting to find global minimum
        
        Algorithm:
        1. Initialize left = 0, current_sum = 0, min_length = infinity
        2. For right in range(len(nums)):
           a. Add nums[right] to current_sum
           b. While current_sum >= target:
              - Update min_length with current window size
              - Remove nums[left] from current_sum and increment left
        3. Return min_length (or 0 if no valid subarray found)
        
        Args:
            target: Target sum threshold
            nums: Array of positive integers
            
        Returns:
            Length of shortest subarray with sum >= target, or 0 if none exists
            
        Time Complexity: O(n) - each element visited at most twice
        Space Complexity: O(1) - only using pointer variables
        
        Step-by-Step Walkthrough:
        target = 7, nums = [2,3,1,2,4,3]
        
        Initial: left=0, sum=0, min_len=∞
        
        Step 1: right=0, add nums[0]=2
        sum=2, sum < target, min_len=∞
        
        Step 2: right=1, add nums[1]=3
        sum=5, sum < target, min_len=∞
        
        Step 3: right=2, add nums[2]=1
        sum=6, sum < target, min_len=∞
        
        Step 4: right=3, add nums[3]=2
        sum=8, sum >= target, min_len=min(∞,4)=4
        Contract: sum=8-2=6, left=1, sum < target, stop contracting
        
        Step 5: right=4, add nums[4]=4
        sum=10, sum >= target, min_len=min(4,4)=4
        Contract: sum=10-3=7, left=2, sum >= target, min_len=min(4,3)=3
        Contract: sum=7-1=6, left=3, sum < target, stop contracting
        
        Step 6: right=5, add nums[5]=3
        sum=9, sum >= target, min_len=min(3,3)=3
        Contract: sum=9-2=7, left=4, sum >= target, min_len=min(3,2)=2
        Contract: sum=7-4=3, left=5, sum < target, stop contracting
        
        Result: min_len = 2
        """
        if not nums or target <= 0:
            return 0
        
        left = 0
        current_sum = 0
        min_length = float('inf')
        
        # Expand window with right pointer
        for right in range(len(nums)):
            # Add current element to window
            current_sum += nums[right]
            
            # Contract window while sum still meets target
            while current_sum >= target:
                # Update minimum length
                min_length = min(min_length, right - left + 1)
                
                # Try to shrink window from left
                current_sum -= nums[left]
                left += 1
        
        return min_length if min_length != float('inf') else 0
    
    @staticmethod
    def sliding_window_with_details(target: int, nums: List[int]) -> dict:
        """
        Enhanced version that returns detailed information about the solution.
        
        Args:
            target: Target sum threshold
            nums: Array of positive integers
            
        Returns:
            Dictionary with solution details including the actual subarray
        """
        if not nums or target <= 0:
            return {'length': 0, 'subarray': [], 'start_index': -1, 'end_index': -1, 'sum': 0}
        
        left = 0
        current_sum = 0
        min_length = float('inf')
        best_start = -1
        best_end = -1
        best_sum = 0
        
        for right in range(len(nums)):
            current_sum += nums[right]
            
            while current_sum >= target:
                if right - left + 1 < min_length:
                    min_length = right - left + 1
                    best_start = left
                    best_end = right
                    best_sum = current_sum
                
                current_sum -= nums[left]
                left += 1
        
        result_subarray = nums[best_start:best_end + 1] if best_start != -1 else []
        final_length = min_length if min_length != float('inf') else 0
        
        return {
            'length': final_length,
            'subarray': result_subarray,
            'start_index': best_start,
            'end_index': best_end,
            'sum': best_sum
        }
    
    @classmethod
    def solve(cls, nums: List[int], target: int) -> int:
        """
        Main solution method using the optimized sliding window approach.
        
        Args:
            nums: Array of positive integers
            target: Target sum threshold
            
        Returns:
            Length of shortest subarray with sum >= target, or 0 if none exists
        """
        return cls.sliding_window_solution(target, nums)
    
    @classmethod
    def compare_solutions(cls, nums: List[int], target: int) -> dict:
        """
        Compare solution approaches for educational purposes.
        
        Args:
            nums: Array of positive integers
            target: Target sum threshold
            
        Returns:
            Dictionary with results from both approaches and performance comparison
        """
        import time
        
        results = {}
        
        # Test brute force approach
        start_time = time.time()
        brute_force_result = cls.brute_force_solution(target, nums)
        brute_force_time = time.time() - start_time
        results['brute_force'] = {
            'result': brute_force_result,
            'time': brute_force_time,
            'complexity': 'O(n²)'
        }
        
        # Test sliding window approach
        start_time = time.time()
        sliding_window_result = cls.sliding_window_solution(target, nums)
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
            'title': 'Minimum Size Subarray Sum',
            'difficulty': 'Easy',
            'pattern': 'Variable-size sliding window (minimum window)',
            'time_complexity': 'O(n)',
            'space_complexity': 'O(1)',
            'key_concepts': [
                'Minimum window pattern',
                'Two-pointer technique',
                'Window contraction optimization',
                'Threshold-based conditions'
            ],
            'learning_objectives': [
                'Master minimum window sliding pattern',
                'Understand expand-then-contract strategy',
                'Practice threshold-based window conditions',
                'Learn minimum optimization in sliding window'
            ],
            'related_problems': [
                'Minimum Window Substring',
                'Longest Subarray with Sum Equal to K',
                'Subarray Sum Equals K'
            ],
            'problem_indicators': [
                'Minimum/shortest subarray',
                'Sum greater than or equal to target',
                'Variable window size needed',
                'Optimization problem'
            ]
        }


def demonstrate_solution():
    """
    Demonstrate the Minimum Size Subarray Sum solution with examples.
    """
    print("=== Minimum Size Subarray Sum ===")
    print()
    
    # Test cases
    test_cases = [
        {
            'target': 7,
            'nums': [2, 3, 1, 2, 4, 3],
            'expected': 2,
            'description': 'Standard example from problem statement'
        },
        {
            'target': 4,
            'nums': [1, 4, 4],
            'expected': 1,
            'description': 'Single element meets target'
        },
        {
            'target': 11,
            'nums': [1, 1, 1, 1, 1, 1, 1, 1],
            'expected': 0,
            'description': 'No subarray meets target'
        },
        {
            'target': 15,
            'nums': [1, 2, 3, 4, 5],
            'expected': 5,
            'description': 'Entire array needed'
        },
        {
            'target': 3,
            'nums': [1, 1, 1, 1, 1, 1, 1, 1],
            'expected': 3,
            'description': 'Multiple valid subarrays of same minimum length'
        }
    ]
    
    solver = MinimumSizeSubarraySum()
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"Test Case {i}: {test_case['description']}")
        print(f"Input: target = {test_case['target']}, nums = {test_case['nums']}")
        print(f"Expected: {test_case['expected']}")
        
        # Get solution
        result = solver.solve(test_case['target'], test_case['nums'])
        print(f"Result: {result}")
        
        # Get detailed solution
        details = solver.sliding_window_with_details(test_case['target'], test_case['nums'])
        if details['length'] > 0:
            print(f"Minimum subarray: {details['subarray']} "
                  f"at indices [{details['start_index']}, {details['end_index']}]")
            print(f"Sum: {details['sum']} (>= {test_case['target']})")
        else:
            print("No subarray found with sum >= target")
        
        # Verify correctness
        is_correct = result == test_case['expected']
        print(f"✓ Correct" if is_correct else f"✗ Incorrect")
        
        print("-" * 50)
        print()


if __name__ == "__main__":
    demonstrate_solution()