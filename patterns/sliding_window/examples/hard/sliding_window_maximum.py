"""
Sliding Window Maximum - LeetCode 239 (Hard)

Problem Statement:
You are given an array of integers nums, there is a sliding window of size k which is moving 
from the very left of the array to the very right. You can only see the k numbers in the window. 
Each time the sliding window moves right by one position.

Return the max sliding window.

Example 1:
Input: nums = [1,3,-1,-3,5,3,6,7], k = 3
Output: [3,3,5,5,6,7]
Explanation: 
Window position                Max
---------------               -----
[1  3  -1] -3  5  3  6  7       3
 1 [3  -1  -3] 5  3  6  7       3
 1  3 [-1  -3  5] 3  6  7       5
 1  3  -1 [-3  5  3] 6  7       5
 1  3  -1  -3 [5  3  6] 7       6
 1  3  -1  -3  5 [3  6  7]      7

Example 2:
Input: nums = [1], k = 1
Output: [1]

This problem requires advanced data structures (deque) to maintain maximum
efficiently as the window slides, demonstrating complex sliding window optimization.
"""

from typing import List
from collections import deque
from patterns.sliding_window.templates import fixed_window_template_advanced


class SlidingWindowMaximum:
    """
    Complete implementation of Sliding Window Maximum problem.
    
    This class demonstrates advanced sliding window with efficient maximum
    tracking using deque data structure for optimal performance.
    
    Problem Classification:
    - Pattern: Fixed-size sliding window with efficient maximum tracking
    - Difficulty: Hard
    - Time Complexity: O(n) with deque, O(n*k) brute force
    - Space Complexity: O(k) for deque storage
    - Keywords: sliding window maximum, deque, monotonic queue
    """
    
    @staticmethod
    def brute_force_solution(nums: List[int], k: int) -> List[int]:
        """
        Brute force approach: Find maximum for each window.
        
        This approach calculates the maximum for each window by examining
        all k elements in the window for each position.
        
        Algorithm:
        1. For each possible window position (0 to n-k)
        2. Find maximum element in current window
        3. Add maximum to result list
        4. Return list of all window maximums
        
        Args:
            nums: Array of integers
            k: Window size
            
        Returns:
            List of maximum values for each window position
            
        Time Complexity: O(n*k) where n=len(nums)
        Space Complexity: O(1) excluding output array
        
        Example Walkthrough:
        nums = [1,3,-1,-3,5,3,6,7], k = 3
        
        Window [1,3,-1]: max = 3
        Window [3,-1,-3]: max = 3
        Window [-1,-3,5]: max = 5
        Window [-3,5,3]: max = 5
        Window [5,3,6]: max = 6
        Window [3,6,7]: max = 7
        
        Result: [3,3,5,5,6,7]
        """
        if not nums or k <= 0 or k > len(nums):
            return []
        
        result = []
        
        # Process each window
        for i in range(len(nums) - k + 1):
            # Find maximum in current window
            window_max = max(nums[i:i + k])
            result.append(window_max)
        
        return result
    
    @staticmethod
    def sliding_window_solution_deque(nums: List[int], k: int) -> List[int]:
        """
        Optimized sliding window approach using deque: O(n) time complexity.
        
        This uses a deque (double-ended queue) to maintain indices of elements
        in decreasing order of their values. The front of deque always contains
        the index of the maximum element in current window.
        
        Algorithm:
        1. Use deque to store indices of array elements
        2. Maintain deque in decreasing order of element values
        3. For each new element:
           a. Remove indices outside current window
           b. Remove indices of smaller elements from back
           c. Add current index to back
           d. Front of deque gives maximum for current window
        
        Args:
            nums: Array of integers
            k: Window size
            
        Returns:
            List of maximum values for each window position
            
        Time Complexity: O(n) - each element added and removed at most once
        Space Complexity: O(k) - deque stores at most k indices
        
        Step-by-Step Walkthrough:
        nums = [1,3,-1,-3,5,3,6,7], k = 3
        
        i=0, num=1: deque=[0], window not ready
        i=1, num=3: 3>1, remove 0, deque=[1], window not ready
        i=2, num=-1: -1<3, deque=[1,2], window ready, max=nums[1]=3
        
        i=3, num=-3: -3<-1, deque=[1,2,3], max=nums[1]=3
        i=4, num=5: remove 1 (out of window), 5>-1, remove 2, 5>-3, remove 3
                   deque=[4], max=nums[4]=5
        i=5, num=3: 3<5, deque=[4,5], max=nums[4]=5
        i=6, num=6: 6>3, remove 5, 6>5, remove 4, deque=[6], max=nums[6]=6
        i=7, num=7: 7>6, remove 6, deque=[7], max=nums[7]=7
        
        Result: [3,3,5,5,6,7]
        """
        if not nums or k <= 0 or k > len(nums):
            return []
        
        result = []
        # Deque stores indices of array elements
        dq = deque()
        
        for i in range(len(nums)):
            # Remove indices that are out of current window
            while dq and dq[0] <= i - k:
                dq.popleft()
            
            # Remove indices of elements smaller than current element
            # This maintains decreasing order in deque
            while dq and nums[dq[-1]] <= nums[i]:
                dq.pop()
            
            # Add current index
            dq.append(i)
            
            # If window is ready (i >= k-1), add maximum to result
            if i >= k - 1:
                result.append(nums[dq[0]])  # Front of deque has maximum
        
        return result
    
    @staticmethod
    def sliding_window_solution_multiset(nums: List[int], k: int) -> List[int]:
        """
        Alternative approach using sorted container (simulated with list).
        
        This approach maintains a sorted list of elements in current window,
        making it easy to find maximum but less efficient than deque approach.
        
        Args:
            nums: Array of integers
            k: Window size
            
        Returns:
            List of maximum values for each window position
            
        Time Complexity: O(n*k*log(k)) - insertion/deletion in sorted list
        Space Complexity: O(k) - sorted list storage
        """
        if not nums or k <= 0 or k > len(nums):
            return []
        
        result = []
        window = []
        
        for i in range(len(nums)):
            # Add current element to sorted window
            # Insert in sorted order
            left, right = 0, len(window)
            while left < right:
                mid = (left + right) // 2
                if window[mid] <= nums[i]:
                    left = mid + 1
                else:
                    right = mid
            window.insert(left, nums[i])
            
            # Remove element that's out of window
            if i >= k:
                # Find and remove the element that's leaving
                leaving_element = nums[i - k]
                window.remove(leaving_element)
            
            # If window is ready, add maximum (last element in sorted list)
            if i >= k - 1:
                result.append(window[-1])
        
        return result
    
    @staticmethod
    def sliding_window_with_details(nums: List[int], k: int) -> dict:
        """
        Enhanced version that returns detailed information about the solution.
        
        Args:
            nums: Array of integers
            k: Window size
            
        Returns:
            Dictionary with solution details including window positions
        """
        if not nums or k <= 0 or k > len(nums):
            return {
                'maximums': [],
                'window_details': [],
                'total_windows': 0
            }
        
        result = []
        window_details = []
        dq = deque()
        
        for i in range(len(nums)):
            # Remove indices out of window
            while dq and dq[0] <= i - k:
                dq.popleft()
            
            # Maintain decreasing order
            while dq and nums[dq[-1]] <= nums[i]:
                dq.pop()
            
            dq.append(i)
            
            # If window is ready
            if i >= k - 1:
                window_start = i - k + 1
                window_end = i
                window_elements = nums[window_start:window_end + 1]
                maximum = nums[dq[0]]
                max_index = dq[0]
                
                result.append(maximum)
                window_details.append({
                    'window_start': window_start,
                    'window_end': window_end,
                    'window_elements': window_elements,
                    'maximum': maximum,
                    'max_index': max_index
                })
        
        return {
            'maximums': result,
            'window_details': window_details,
            'total_windows': len(result)
        }
    
    @classmethod
    def solve(cls, nums: List[int], k: int) -> List[int]:
        """
        Main solution method using the optimized deque approach.
        
        Args:
            nums: Array of integers
            k: Window size
            
        Returns:
            List of maximum values for each window position
        """
        return cls.sliding_window_solution_deque(nums, k)
    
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
        
        # Test deque approach
        start_time = time.time()
        deque_result = cls.sliding_window_solution_deque(nums, k)
        deque_time = time.time() - start_time
        results['deque_approach'] = {
            'result': deque_result,
            'time': deque_time,
            'complexity': 'O(n)'
        }
        
        # Test multiset approach (only for small inputs due to complexity)
        if len(nums) <= 1000:
            start_time = time.time()
            multiset_result = cls.sliding_window_solution_multiset(nums, k)
            multiset_time = time.time() - start_time
            results['multiset_approach'] = {
                'result': multiset_result,
                'time': multiset_time,
                'complexity': 'O(n*k*log(k))'
            }
        
        # Verify all solutions produce the same result
        all_results = [result['result'] for result in results.values()]
        results['all_match'] = all(r == all_results[0] for r in all_results)
        
        return results
    
    @staticmethod
    def get_problem_info() -> dict:
        """
        Get comprehensive information about this problem.
        
        Returns:
            Dictionary with problem metadata and learning objectives
        """
        return {
            'title': 'Sliding Window Maximum',
            'leetcode_number': 239,
            'difficulty': 'Hard',
            'pattern': 'Fixed-size sliding window with efficient maximum tracking',
            'time_complexity': 'O(n)',
            'space_complexity': 'O(k)',
            'key_concepts': [
                'Monotonic deque',
                'Efficient maximum tracking',
                'Advanced data structure usage',
                'Amortized time complexity'
            ],
            'learning_objectives': [
                'Master monotonic deque technique',
                'Understand amortized analysis',
                'Learn advanced sliding window optimizations',
                'Practice complex data structure applications'
            ],
            'related_problems': [
                'Sliding Window Minimum',
                'Largest Rectangle in Histogram',
                'Constrained Subsequence Sum'
            ],
            'problem_indicators': [
                'Maximum/minimum in sliding window',
                'Efficient range queries',
                'Monotonic data structure needed',
                'Advanced optimization required'
            ]
        }


def demonstrate_solution():
    """
    Demonstrate the Sliding Window Maximum solution with examples.
    """
    print("=== Sliding Window Maximum - LeetCode 239 ===")
    print()
    
    # Test cases
    test_cases = [
        {
            'nums': [1, 3, -1, -3, 5, 3, 6, 7],
            'k': 3,
            'expected': [3, 3, 5, 5, 6, 7],
            'description': 'Standard example from problem statement'
        },
        {
            'nums': [1],
            'k': 1,
            'expected': [1],
            'description': 'Single element array'
        },
        {
            'nums': [1, -1],
            'k': 1,
            'expected': [1, -1],
            'description': 'Window size 1'
        },
        {
            'nums': [9, 11],
            'k': 2,
            'expected': [11],
            'description': 'Window size equals array length'
        },
        {
            'nums': [4, -2, -3, 4, -1, -2, 1, 5, -3],
            'k': 5,
            'expected': [4, 4, 4, 5, 5],
            'description': 'Complex case with negative numbers'
        }
    ]
    
    solver = SlidingWindowMaximum()
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"Test Case {i}: {test_case['description']}")
        print(f"Input: nums = {test_case['nums']}, k = {test_case['k']}")
        print(f"Expected: {test_case['expected']}")
        
        # Get solution
        result = solver.solve(test_case['nums'], test_case['k'])
        print(f"Result: {result}")
        
        # Get detailed solution for first test case
        if i == 1:
            print("\\n--- Detailed Window Analysis ---")
            details = solver.sliding_window_with_details(test_case['nums'], test_case['k'])
            for j, window_info in enumerate(details['window_details']):
                print(f"Window {j+1}: {window_info['window_elements']} -> "
                      f"max = {window_info['maximum']} "
                      f"(at index {window_info['max_index']})")
        
        # Verify correctness
        is_correct = result == test_case['expected']
        print(f"✓ Correct" if is_correct else f"✗ Incorrect")
        
        print("-" * 50)
        print()


if __name__ == "__main__":
    demonstrate_solution()