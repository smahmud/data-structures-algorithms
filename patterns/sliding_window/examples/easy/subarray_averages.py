"""
Find All Averages of Subarrays of Size K (Easy)

Problem Statement:
Given an array of integers and a number k, find the average of all contiguous
subarrays of size k.

Example 1:
Input: nums = [1, 3, 2, 6, -1, 4, 1, 8, 2], k = 5
Output: [2.2, 2.8, 2.4, 3.6, 2.8]
Explanation: 
- Average of [1, 3, 2, 6, -1] = (1+3+2+6-1)/5 = 2.2
- Average of [3, 2, 6, -1, 4] = (3+2+6-1+4)/5 = 2.8
- Average of [2, 6, -1, 4, 1] = (2+6-1+4+1)/5 = 2.4
- Average of [6, -1, 4, 1, 8] = (6-1+4+1+8)/5 = 3.6
- Average of [-1, 4, 1, 8, 2] = (-1+4+1+8+2)/5 = 2.8

Example 2:
Input: nums = [1, 2, 3, 4, 5], k = 3
Output: [2.0, 3.0, 4.0]

This problem is excellent for understanding how sliding window can be applied
to generate multiple results rather than finding a single optimal value.
It demonstrates the pattern where we process each window position.
"""

from typing import List
from patterns.sliding_window.templates import fixed_window_template_basic


class SubarrayAverages:
    """
    Complete implementation of Find All Averages of Subarrays of Size K problem.
    
    This class demonstrates how sliding window can be used to efficiently
    compute results for all possible windows, not just find an optimal one.
    
    Problem Classification:
    - Pattern: Fixed-size sliding window (result generation)
    - Difficulty: Easy
    - Time Complexity: O(n) with sliding window, O(n*k) brute force
    - Space Complexity: O(n-k+1) for storing results
    - Keywords: all subarrays, averages, fixed size k, consecutive elements
    """
    
    @staticmethod
    def brute_force_solution(nums: List[int], k: int) -> List[float]:
        """
        Brute force approach: Calculate average for every possible window.
        
        This approach recalculates the sum for each window from scratch,
        demonstrating the inefficiency that sliding window optimizes.
        
        Algorithm:
        1. For each possible starting position (0 to n-k)
        2. Calculate sum of k consecutive elements starting at that position
        3. Divide sum by k to get average
        4. Add average to result list
        5. Return list of all averages
        
        Args:
            nums: Array of integers
            k: Window size
            
        Returns:
            List of averages for all subarrays of size k
            
        Time Complexity: O(n*k) - for each of n-k+1 positions, sum k elements
        Space Complexity: O(n-k+1) - for storing result averages
        
        Example Walkthrough:
        nums = [1, 3, 2, 6, -1], k = 3
        
        Position 0: [1, 3, 2] -> sum = 6, avg = 2.0
        Position 1: [3, 2, 6] -> sum = 11, avg = 3.67
        Position 2: [2, 6, -1] -> sum = 7, avg = 2.33
        
        Result: [2.0, 3.67, 2.33]
        """
        if not nums or k <= 0 or k > len(nums):
            return []
        
        averages = []
        
        # Calculate average for each possible window
        for i in range(len(nums) - k + 1):
            # Calculate sum of current window
            window_sum = 0
            for j in range(i, i + k):
                window_sum += nums[j]
            
            # Calculate and store average
            average = window_sum / k
            averages.append(average)
        
        return averages
    
    @staticmethod
    def sliding_window_solution(nums: List[int], k: int) -> List[float]:
        """
        Optimized sliding window approach: O(n) time complexity.
        
        Instead of recalculating the sum for each window, we maintain a running
        sum and update it by removing the leftmost element and adding the
        rightmost element as we slide the window.
        
        Algorithm:
        1. Calculate sum of first k elements
        2. Add first average to result list
        3. For each subsequent position:
           - Remove element leaving the window (nums[i-k])
           - Add element entering the window (nums[i])
           - Calculate new average and add to result
        4. Return list of all averages
        
        Args:
            nums: Array of integers
            k: Window size
            
        Returns:
            List of averages for all subarrays of size k
            
        Time Complexity: O(n) - visit each element at most twice
        Space Complexity: O(n-k+1) - for storing result averages
        
        Step-by-Step Walkthrough:
        nums = [1, 3, 2, 6, -1], k = 3
        
        Step 1: Calculate first window sum and average
        window_sum = 1 + 3 + 2 = 6
        averages = [6/3] = [2.0]
        
        Step 2: Slide to position 1 (window: [3, 2, 6])
        window_sum = 6 - nums[0] + nums[3] = 6 - 1 + 6 = 11
        averages = [2.0, 11/3] = [2.0, 3.67]
        
        Step 3: Slide to position 2 (window: [2, 6, -1])
        window_sum = 11 - nums[1] + nums[4] = 11 - 3 + (-1) = 7
        averages = [2.0, 3.67, 7/3] = [2.0, 3.67, 2.33]
        
        Result: [2.0, 3.67, 2.33]
        """
        if not nums or k <= 0 or k > len(nums):
            return []
        
        averages = []
        
        # Step 1: Calculate sum of first window
        window_sum = sum(nums[:k])
        averages.append(window_sum / k)
        
        # Step 2: Slide the window through the rest of the array
        for i in range(k, len(nums)):
            # Sliding window optimization:
            # Remove element leaving window, add element entering window
            window_sum = window_sum - nums[i - k] + nums[i]
            
            # Calculate and store average
            averages.append(window_sum / k)
        
        return averages
    
    @staticmethod
    def sliding_window_with_details(nums: List[int], k: int) -> List[dict]:
        """
        Enhanced version that returns detailed information about each window.
        
        This variation provides educational value by showing the actual
        subarray elements, sum, and average for each window position.
        
        Args:
            nums: Array of integers
            k: Window size
            
        Returns:
            List of dictionaries with window details
        """
        if not nums or k <= 0 or k > len(nums):
            return []
        
        results = []
        window_sum = sum(nums[:k])
        
        # First window
        results.append({
            'window': nums[:k],
            'start_index': 0,
            'end_index': k - 1,
            'sum': window_sum,
            'average': window_sum / k
        })
        
        # Slide through remaining positions
        for i in range(k, len(nums)):
            window_sum = window_sum - nums[i - k] + nums[i]
            results.append({
                'window': nums[i - k + 1:i + 1],
                'start_index': i - k + 1,
                'end_index': i,
                'sum': window_sum,
                'average': window_sum / k
            })
        
        return results
    
    @classmethod
    def solve(cls, nums: List[int], k: int) -> List[float]:
        """
        Main solution method using the optimized sliding window approach.
        
        Args:
            nums: Array of integers
            k: Window size
            
        Returns:
            List of averages for all subarrays of size k
        """
        return cls.sliding_window_solution(nums, k)
    
    @classmethod
    def compare_solutions(cls, nums: List[int], k: int) -> dict:
        """
        Compare solution approaches for educational purposes.
        
        Args:
            nums: Array of integers
            k: Window size
            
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
        
        # Verify results match (with floating point tolerance)
        results['all_match'] = (
            len(brute_force_result) == len(sliding_window_result) and
            all(abs(a - b) < 1e-9 for a, b in zip(brute_force_result, sliding_window_result))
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
            'title': 'Find All Averages of Subarrays of Size K',
            'difficulty': 'Easy',
            'pattern': 'Fixed-size sliding window (result generation)',
            'time_complexity': 'O(n)',
            'space_complexity': 'O(n-k+1)',
            'key_concepts': [
                'Fixed window size',
                'Sliding window for multiple results',
                'Incremental sum calculation',
                'Average computation'
            ],
            'learning_objectives': [
                'Apply sliding window to generate all results',
                'Understand sliding window beyond optimization problems',
                'Practice maintaining running calculations',
                'Learn to process all window positions efficiently'
            ],
            'related_problems': [
                'Maximum Average Subarray I',
                'Maximum Sum Subarray of Size K',
                'Sliding Window Maximum'
            ],
            'problem_indicators': [
                'All subarrays of size k',
                'Find averages/sums for each window',
                'Process every possible window',
                'Generate list of results'
            ]
        }


def demonstrate_solution():
    """
    Demonstrate the Subarray Averages solution with examples.
    """
    print("=== Find All Averages of Subarrays of Size K ===")
    print()
    
    # Test cases
    test_cases = [
        {
            'nums': [1, 3, 2, 6, -1, 4, 1, 8, 2],
            'k': 5,
            'expected': [2.2, 2.8, 2.4, 3.6, 2.8],
            'description': 'Standard example from problem statement'
        },
        {
            'nums': [1, 2, 3, 4, 5],
            'k': 3,
            'expected': [2.0, 3.0, 4.0],
            'description': 'Simple ascending sequence'
        },
        {
            'nums': [5, 5, 5, 5],
            'k': 2,
            'expected': [5.0, 5.0, 5.0],
            'description': 'All identical elements'
        },
        {
            'nums': [1, -1, 1, -1, 1],
            'k': 3,
            'expected': [1/3, -1/3, 1/3],
            'description': 'Alternating positive/negative'
        }
    ]
    
    solver = SubarrayAverages()
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"Test Case {i}: {test_case['description']}")
        print(f"Input: nums = {test_case['nums']}, k = {test_case['k']}")
        print(f"Expected: {[round(x, 2) for x in test_case['expected']]}")
        
        # Get solution
        result = solver.solve(test_case['nums'], test_case['k'])
        print(f"Result: {[round(x, 2) for x in result]}")
        
        # Verify correctness
        is_correct = (
            len(result) == len(test_case['expected']) and
            all(abs(a - b) < 1e-9 for a, b in zip(result, test_case['expected']))
        )
        print(f"✓ Correct" if is_correct else f"✗ Incorrect")
        
        # Show detailed breakdown for first test case
        if i == 1:
            print("\\n--- Detailed Window Breakdown ---")
            details = solver.sliding_window_with_details(test_case['nums'], test_case['k'])
            for j, detail in enumerate(details):
                print(f"Window {j+1}: {detail['window']} -> "
                      f"sum={detail['sum']}, avg={detail['average']:.2f}")
        
        print("-" * 50)
        print()


if __name__ == "__main__":
    demonstrate_solution()