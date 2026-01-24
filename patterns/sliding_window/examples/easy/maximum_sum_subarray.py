"""
Maximum Sum Subarray of Size K (Easy)

Problem Statement:
Given an array of integers and a number k, find the maximum sum of any contiguous
subarray of size k.

Example 1:
Input: nums = [2, 1, 5, 1, 3, 2], k = 3
Output: 9
Explanation: Subarray with maximum sum is [5, 1, 3] with sum = 9

Example 2:
Input: nums = [2, 3, 4, 1, 5], k = 2
Output: 7
Explanation: Subarray with maximum sum is [3, 4] with sum = 7

This is one of the most fundamental sliding window problems and serves as
an excellent introduction to the pattern. It directly demonstrates the
optimization from O(n*k) brute force to O(n) sliding window.
"""

from typing import List, Tuple
from patterns.sliding_window.templates import fixed_window_template_optimized_sum


class MaximumSumSubarray:
    """
    Complete implementation of Maximum Sum Subarray of Size K problem.
    
    This class provides multiple solution approaches and comprehensive educational
    content to help understand the sliding window pattern fundamentals.
    
    Problem Classification:
    - Pattern: Fixed-size sliding window
    - Difficulty: Easy
    - Time Complexity: O(n) with sliding window, O(n*k) brute force
    - Space Complexity: O(1)
    - Keywords: maximum sum, subarray, fixed size k, consecutive elements
    """
    
    @staticmethod
    def brute_force_solution(nums: List[int], k: int) -> int:
        """
        Brute force approach: Calculate sum for every possible window.
        
        This approach helps understand what sliding window optimizes by showing
        the inefficient method first.
        
        Algorithm:
        1. For each possible starting position (0 to n-k)
        2. Calculate sum of k consecutive elements starting at that position
        3. Track the maximum sum found
        4. Return the maximum sum
        
        Args:
            nums: Array of integers
            k: Window size (number of consecutive elements)
            
        Returns:
            Maximum sum among all subarrays of size k
            
        Time Complexity: O(n*k) - for each of n-k+1 positions, sum k elements
        Space Complexity: O(1) - only using variables for tracking
        
        Example Walkthrough:
        nums = [2, 1, 5, 1, 3, 2], k = 3
        
        Position 0: [2, 1, 5] -> sum = 8
        Position 1: [1, 5, 1] -> sum = 7  
        Position 2: [5, 1, 3] -> sum = 9  <- Maximum
        Position 3: [1, 3, 2] -> sum = 6
        
        Maximum sum = 9
        """
        if not nums or k <= 0 or k > len(nums):
            return 0
        
        max_sum = float('-inf')
        
        # Try every possible window starting position
        for i in range(len(nums) - k + 1):
            # Calculate sum of current window
            current_sum = 0
            for j in range(i, i + k):
                current_sum += nums[j]
            
            # Update maximum sum
            max_sum = max(max_sum, current_sum)
        
        return max_sum
    
    @staticmethod
    def sliding_window_solution(nums: List[int], k: int) -> int:
        """
        Optimized sliding window approach: O(n) time complexity.
        
        The key insight: instead of recalculating the entire sum for each window,
        we can slide the window by removing the leftmost element and adding the
        rightmost element. This reduces redundant calculations.
        
        Algorithm:
        1. Calculate sum of first k elements (initial window)
        2. Initialize max_sum with this first window sum
        3. For each subsequent position:
           - Remove the element leaving the window (nums[i-k])
           - Add the element entering the window (nums[i])
           - Update max_sum if current sum is better
        4. Return max_sum
        
        Args:
            nums: Array of integers
            k: Window size
            
        Returns:
            Maximum sum among all subarrays of size k
            
        Time Complexity: O(n) - visit each element at most twice
        Space Complexity: O(1) - only using sum variables
        
        Step-by-Step Walkthrough:
        nums = [2, 1, 5, 1, 3, 2], k = 3
        
        Step 1: Calculate first window sum
        window_sum = 2 + 1 + 5 = 8
        max_sum = 8
        
        Step 2: Slide to position 1 (window: [1, 5, 1])
        window_sum = 8 - nums[0] + nums[3] = 8 - 2 + 1 = 7
        max_sum = max(8, 7) = 8
        
        Step 3: Slide to position 2 (window: [5, 1, 3])
        window_sum = 7 - nums[1] + nums[4] = 7 - 1 + 3 = 9
        max_sum = max(8, 9) = 9
        
        Step 4: Slide to position 3 (window: [1, 3, 2])
        window_sum = 9 - nums[2] + nums[5] = 9 - 5 + 2 = 6
        max_sum = max(9, 6) = 9
        
        Result: max_sum = 9
        """
        if not nums or k <= 0 or k > len(nums):
            return 0
        
        # Step 1: Calculate sum of first window
        window_sum = sum(nums[:k])
        max_sum = window_sum
        
        # Step 2: Slide the window through the rest of the array
        for i in range(k, len(nums)):
            # Sliding window optimization:
            # Remove element leaving window, add element entering window
            window_sum = window_sum - nums[i - k] + nums[i]
            
            # Update maximum sum
            max_sum = max(max_sum, window_sum)
        
        return max_sum
    
    @staticmethod
    def template_based_solution(nums: List[int], k: int) -> int:
        """
        Solution using our reusable sliding window template.
        
        This demonstrates how our fixed window template can be directly
        applied to this problem since it's already optimized for sum operations.
        
        Args:
            nums: Array of integers
            k: Window size
            
        Returns:
            Maximum sum using template approach
        """
        if not nums or k <= 0 or k > len(nums):
            return 0
        
        # Our template is already optimized for maximum sum problems
        return fixed_window_template_optimized_sum(nums, k)
    
    @staticmethod
    def find_maximum_sum_subarray_with_indices(nums: List[int], k: int) -> Tuple[int, int, int]:
        """
        Enhanced version that also returns the starting index of the maximum subarray.
        
        This variation is useful when you need to know not just the maximum sum,
        but also where the optimal subarray is located.
        
        Args:
            nums: Array of integers
            k: Window size
            
        Returns:
            Tuple of (max_sum, start_index, end_index)
        """
        if not nums or k <= 0 or k > len(nums):
            return 0, -1, -1
        
        # Calculate sum of first window
        window_sum = sum(nums[:k])
        max_sum = window_sum
        max_start_index = 0
        
        # Slide the window
        for i in range(k, len(nums)):
            window_sum = window_sum - nums[i - k] + nums[i]
            
            if window_sum > max_sum:
                max_sum = window_sum
                max_start_index = i - k + 1
        
        return max_sum, max_start_index, max_start_index + k - 1
    
    @classmethod
    def solve(cls, nums: List[int], k: int) -> int:
        """
        Main solution method using the optimized sliding window approach.
        
        Args:
            nums: Array of integers
            k: Window size
            
        Returns:
            Maximum sum among all subarrays of size k
        """
        return cls.sliding_window_solution(nums, k)
    
    @classmethod
    def compare_solutions(cls, nums: List[int], k: int) -> dict:
        """
        Compare all solution approaches for educational purposes.
        
        Args:
            nums: Array of integers
            k: Window size
            
        Returns:
            Dictionary with results from all approaches and performance comparison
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
            'complexity': 'O(n*k)'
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
        
        # Test template-based approach
        start_time = time.time()
        template_result = cls.template_based_solution(nums, k)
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
            'title': 'Maximum Sum Subarray of Size K',
            'difficulty': 'Easy',
            'pattern': 'Fixed-size sliding window',
            'time_complexity': 'O(n)',
            'space_complexity': 'O(1)',
            'key_concepts': [
                'Fixed window size',
                'Sliding window optimization',
                'Sum calculation efficiency',
                'Maximum value tracking'
            ],
            'learning_objectives': [
                'Master the basic sliding window pattern',
                'Understand the O(n*k) to O(n) optimization',
                'Practice incremental sum calculation',
                'Learn to identify fixed-window problems'
            ],
            'related_problems': [
                'Maximum Average Subarray I',
                'Minimum Size Subarray Sum',
                'Subarray Sum Equals K'
            ],
            'problem_indicators': [
                'Fixed size k mentioned',
                'Maximum sum of consecutive elements',
                'Subarray of specific length',
                'Contiguous elements'
            ]
        }


def demonstrate_solution():
    """
    Demonstrate the Maximum Sum Subarray solution with examples.
    """
    print("=== Maximum Sum Subarray of Size K ===")
    print()
    
    # Test cases
    test_cases = [
        {
            'nums': [2, 1, 5, 1, 3, 2],
            'k': 3,
            'expected': 9,
            'description': 'Standard example with positive numbers'
        },
        {
            'nums': [2, 3, 4, 1, 5],
            'k': 2,
            'expected': 7,
            'description': 'Another positive example'
        },
        {
            'nums': [-1, -2, -3, -4, -5],
            'k': 2,
            'expected': -3,
            'description': 'All negative numbers'
        },
        {
            'nums': [1, 4, 2, 10, 23, 3, 1, 0, 20],
            'k': 4,
            'expected': 39,
            'description': 'Larger array with mixed values'
        }
    ]
    
    solver = MaximumSumSubarray()
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"Test Case {i}: {test_case['description']}")
        print(f"Input: nums = {test_case['nums']}, k = {test_case['k']}")
        print(f"Expected: {test_case['expected']}")
        
        # Get solution
        result = solver.solve(test_case['nums'], test_case['k'])
        print(f"Result: {result}")
        
        # Get subarray with indices
        max_sum, start_idx, end_idx = solver.find_maximum_sum_subarray_with_indices(
            test_case['nums'], test_case['k']
        )
        if start_idx != -1:
            subarray = test_case['nums'][start_idx:end_idx + 1]
            print(f"Maximum subarray: {subarray} at indices [{start_idx}, {end_idx}]")
        
        # Verify correctness
        is_correct = result == test_case['expected']
        print(f"✓ Correct" if is_correct else f"✗ Incorrect")
        
        print("-" * 50)
        print()


if __name__ == "__main__":
    demonstrate_solution()