"""
Maximum Average Subarray I - LeetCode 643 (Easy)

Problem Statement:
You are given an integer array nums consisting of n elements, and an integer k.
Find a contiguous subarray whose length is equal to k that has the maximum average value
and return this maximum average value.

Example 1:
Input: nums = [1,12,-5,-6,50,3], k = 4
Output: 12.75000
Explanation: Maximum average is (12-5-6+50)/4 = 51/4 = 12.75

Example 2:
Input: nums = [5], k = 1
Output: 5.00000

This problem is a perfect introduction to the fixed-size sliding window pattern.
It demonstrates the core optimization: instead of recalculating the sum for each
window, we slide the window by removing the leftmost element and adding the
rightmost element.
"""

from typing import List, Tuple
from patterns.sliding_window.templates import fixed_window_template_optimized_sum


class MaximumAverageSubarray:
    """
    Complete implementation of Maximum Average Subarray I problem.
    
    This class demonstrates both brute force and optimized sliding window approaches,
    providing educational value by showing the performance difference and explaining
    the sliding window optimization step by step.
    
    Problem Classification:
    - Pattern: Fixed-size sliding window
    - Difficulty: Easy
    - Time Complexity: O(n) with sliding window, O(n*k) brute force
    - Space Complexity: O(1)
    - Keywords: maximum, average, subarray, fixed size k, consecutive elements
    """
    
    @staticmethod
    def brute_force_solution(nums: List[int], k: int) -> float:
        """
        Brute force approach: Calculate sum for every possible window.
        
        This approach demonstrates the naive solution that sliding window optimizes.
        For educational purposes, we show this first to highlight the improvement.
        
        Algorithm:
        1. For each possible starting position (0 to n-k)
        2. Calculate sum of k consecutive elements
        3. Track maximum sum found
        4. Return maximum sum divided by k
        
        Args:
            nums: Array of integers
            k: Window size (number of consecutive elements)
            
        Returns:
            Maximum average value among all subarrays of size k
            
        Time Complexity: O(n*k) - for each of n-k+1 positions, sum k elements
        Space Complexity: O(1) - only using variables for tracking
        
        Example Walkthrough:
        nums = [1, 12, -5, -6, 50, 3], k = 4
        
        Window 1: [1, 12, -5, -6] -> sum = 2, avg = 0.5
        Window 2: [12, -5, -6, 50] -> sum = 51, avg = 12.75
        Window 3: [-5, -6, 50, 3] -> sum = 42, avg = 10.5
        
        Maximum average = 12.75
        """
        if not nums or k <= 0 or k > len(nums):
            return 0.0
        
        max_sum = float('-inf')
        
        # Try every possible window starting position
        for i in range(len(nums) - k + 1):
            # Calculate sum of current window
            current_sum = 0
            for j in range(i, i + k):
                current_sum += nums[j]
            
            # Update maximum sum if current is better
            max_sum = max(max_sum, current_sum)
        
        # Return maximum average
        return max_sum / k
    
    @staticmethod
    def sliding_window_solution(nums: List[int], k: int) -> float:
        """
        Optimized sliding window approach: O(n) time complexity.
        
        This is the core sliding window optimization. Instead of recalculating
        the entire sum for each window, we:
        1. Calculate sum of first window
        2. For each subsequent position, remove leftmost element and add rightmost
        3. This reduces time complexity from O(n*k) to O(n)
        
        Algorithm:
        1. Calculate sum of first k elements
        2. Initialize max_sum with this first window sum
        3. Slide window: for each new position
           - Remove element leaving the window (nums[i-k])
           - Add element entering the window (nums[i])
           - Update max_sum if current sum is better
        4. Return max_sum / k
        
        Args:
            nums: Array of integers
            k: Window size
            
        Returns:
            Maximum average value among all subarrays of size k
            
        Time Complexity: O(n) - visit each element at most twice
        Space Complexity: O(1) - only using sum variables
        
        Step-by-Step Walkthrough:
        nums = [1, 12, -5, -6, 50, 3], k = 4
        
        Step 1: Calculate first window sum
        window_sum = 1 + 12 + (-5) + (-6) = 2
        max_sum = 2
        
        Step 2: Slide window (i = 4, window now [12, -5, -6, 50])
        window_sum = 2 - nums[0] + nums[4] = 2 - 1 + 50 = 51
        max_sum = max(2, 51) = 51
        
        Step 3: Slide window (i = 5, window now [-5, -6, 50, 3])
        window_sum = 51 - nums[1] + nums[5] = 51 - 12 + 3 = 42
        max_sum = max(51, 42) = 51
        
        Result: max_sum / k = 51 / 4 = 12.75
        """
        if not nums or k <= 0 or k > len(nums):
            return 0.0
        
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
        
        # Step 3: Return maximum average
        return max_sum / k
    
    @staticmethod
    def template_based_solution(nums: List[int], k: int) -> float:
        """
        Solution using our reusable sliding window template.
        
        This demonstrates how to adapt our fixed window template for this
        specific problem. The template handles the sliding window logic,
        and we just need to divide by k to get the average.
        
        Args:
            nums: Array of integers
            k: Window size
            
        Returns:
            Maximum average value using template approach
        """
        if not nums or k <= 0 or k > len(nums):
            return 0.0
        
        # Use our optimized sum template
        max_sum = fixed_window_template_optimized_sum(nums, k)
        return max_sum / k
    
    @classmethod
    def solve(cls, nums: List[int], k: int) -> float:
        """
        Main solution method using the optimized sliding window approach.
        
        Args:
            nums: Array of integers
            k: Window size
            
        Returns:
            Maximum average value among all subarrays of size k
        """
        return cls.sliding_window_solution(nums, k)
    
    @classmethod
    def compare_solutions(cls, nums: List[int], k: int) -> dict:
        """
        Compare all three solution approaches for educational purposes.
        
        This method runs all implementations and verifies they produce
        the same result, while also measuring their relative performance.
        
        Args:
            nums: Array of integers
            k: Window size
            
        Returns:
            Dictionary with results from all approaches and verification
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
            abs(brute_force_result - sliding_window_result) < 1e-9 and
            abs(sliding_window_result - template_result) < 1e-9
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
            'title': 'Maximum Average Subarray I',
            'leetcode_number': 643,
            'difficulty': 'Easy',
            'pattern': 'Fixed-size sliding window',
            'time_complexity': 'O(n)',
            'space_complexity': 'O(1)',
            'key_concepts': [
                'Fixed window size',
                'Sliding window optimization',
                'Sum calculation efficiency',
                'Average computation'
            ],
            'learning_objectives': [
                'Understand the sliding window pattern',
                'See the optimization from O(n*k) to O(n)',
                'Learn incremental sum calculation',
                'Practice fixed-size window problems'
            ],
            'related_problems': [
                'Maximum Sum Subarray of Size K',
                'Minimum Size Subarray Sum',
                'Sliding Window Maximum'
            ],
            'problem_indicators': [
                'Fixed size k mentioned',
                'Maximum/minimum of consecutive elements',
                'Subarray of specific length',
                'Average calculation'
            ]
        }


def demonstrate_solution():
    """
    Demonstrate the Maximum Average Subarray solution with examples.
    
    This function provides a complete walkthrough of the problem with
    multiple test cases and detailed explanations.
    """
    print("=== Maximum Average Subarray I - LeetCode 643 ===")
    print()
    
    # Test cases
    test_cases = [
        {
            'nums': [1, 12, -5, -6, 50, 3],
            'k': 4,
            'expected': 12.75,
            'description': 'Standard example with mixed positive/negative numbers'
        },
        {
            'nums': [5],
            'k': 1,
            'expected': 5.0,
            'description': 'Single element array'
        },
        {
            'nums': [0, 1, 1, 3, 3],
            'k': 4,
            'expected': 2.0,
            'description': 'Small positive numbers'
        },
        {
            'nums': [-1, -2, -3, -4, -5],
            'k': 3,
            'expected': -2.0,
            'description': 'All negative numbers'
        }
    ]
    
    solver = MaximumAverageSubarray()
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"Test Case {i}: {test_case['description']}")
        print(f"Input: nums = {test_case['nums']}, k = {test_case['k']}")
        print(f"Expected: {test_case['expected']}")
        
        # Get solution
        result = solver.solve(test_case['nums'], test_case['k'])
        print(f"Result: {result}")
        
        # Verify correctness
        is_correct = abs(result - test_case['expected']) < 1e-9
        print(f"✓ Correct" if is_correct else f"✗ Incorrect")
        
        # Show comparison of approaches for first test case
        if i == 1:
            print("\n--- Solution Comparison ---")
            comparison = solver.compare_solutions(test_case['nums'], test_case['k'])
            
            for approach, data in comparison.items():
                if approach != 'all_match':
                    print(f"{approach.replace('_', ' ').title()}: {data['result']:.5f} "
                          f"({data['complexity']}) - {data['time']:.6f}s")
            
            print(f"All solutions match: {'✓' if comparison['all_match'] else '✗'}")
        
        print("-" * 50)
        print()


if __name__ == "__main__":
    demonstrate_solution()