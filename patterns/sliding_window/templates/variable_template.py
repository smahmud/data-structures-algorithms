"""
Variable-Size Sliding Window Template

This module provides clean, reusable templates for solving variable-size sliding window problems.
The templates demonstrate the expand/contract pattern and provide step-by-step guidance for
different types of variable window problems.

Educational Purpose:
- Demonstrates the two-pointer technique for variable windows
- Shows expand/contract decision logic
- Provides templates for common problem patterns
- Includes comprehensive problem-solving guidance

Template Usage:
1. Identify if your problem needs variable window size
2. Choose appropriate template based on problem type
3. Customize condition functions for your specific requirements
4. Add any additional state tracking needed
5. Test with various input scenarios
"""

from typing import Any, Callable, Dict, List, Set, TypeVar, Union
from collections import defaultdict


def variable_window_template_basic(arr: List[Any], target: Any) -> int:
    """
    BASIC TEMPLATE: Variable window for "find longest/shortest subarray" problems.
    
    This template handles the most common variable window pattern where you need
    to find the optimal (longest or shortest) subarray that satisfies some condition.
    
    Problem Pattern Recognition:
    - "Find longest subarray with sum equal to target"
    - "Find shortest subarray with sum >= target"
    - "Longest substring with at most k distinct characters"
    - "Minimum window substring"
    
    Core Algorithm Pattern:
    1. Use two pointers (left, right) to represent window boundaries
    2. Expand window by moving right pointer
    3. Contract window by moving left pointer when condition is violated
    4. Track optimal result throughout the process
    
    Args:
        arr: Input array
        target: Target value for the condition
        
    Returns:
        Length of optimal subarray (or -1 if not found)
        
    Time Complexity: O(n) - each element visited at most twice
    Space Complexity: O(1) - only using pointer variables
    """
    # STEP 1: Initialize pointers and tracking variables
    left = 0
    right = 0
    current_sum = 0
    optimal_length = 0  # For "longest" problems, use 0 as initial
    # optimal_length = float('inf')  # For "shortest" problems, use infinity
    
    # STEP 2: Expand window by moving right pointer
    while right < len(arr):
        # Add current element to window
        current_sum += arr[right]
        
        # STEP 3: Contract window if condition is violated
        # Adjust this condition based on your specific problem
        while current_sum > target and left <= right:
            current_sum -= arr[left]
            left += 1
        
        # STEP 4: Update optimal result if current window is valid
        if current_sum == target:  # Adjust condition for your problem
            optimal_length = max(optimal_length, right - left + 1)
            # For shortest: optimal_length = min(optimal_length, right - left + 1)
        
        # STEP 5: Move right pointer to expand window
        right += 1
    
    return optimal_length if optimal_length > 0 else -1


def variable_window_template_with_frequency(arr: List[Any], k: int) -> int:
    """
    FREQUENCY TEMPLATE: Variable window with character/element frequency tracking.
    
    This template is perfect for problems involving character frequencies,
    distinct elements, or any scenario where you need to track element counts.
    
    Common Problem Types:
    - "Longest substring with at most k distinct characters"
    - "Longest substring with exactly k distinct characters"
    - "Longest substring without repeating characters"
    - "Find all anagrams in a string"
    
    Key Techniques:
    1. Use dictionary/map to track element frequencies
    2. Maintain count of distinct elements
    3. Expand when condition allows, contract when violated
    4. Update frequency map during expand/contract operations
    
    Args:
        arr: Input array/string
        k: Parameter for the condition (e.g., max distinct characters)
        
    Returns:
        Length of optimal subarray
    """
    # STEP 1: Initialize tracking structures
    left = 0
    frequency_map = defaultdict(int)  # Track element frequencies
    distinct_count = 0  # Track number of distinct elements
    max_length = 0
    
    # STEP 2: Expand window with right pointer
    for right in range(len(arr)):
        # Add current element to window
        element = arr[right]
        
        # Update frequency tracking
        if frequency_map[element] == 0:
            distinct_count += 1  # New distinct element
        frequency_map[element] += 1
        
        # STEP 3: Contract window if condition is violated
        # Example condition: at most k distinct characters
        while distinct_count > k:
            left_element = arr[left]
            frequency_map[left_element] -= 1
            
            # Remove element if frequency becomes 0
            if frequency_map[left_element] == 0:
                distinct_count -= 1
            
            left += 1
        
        # STEP 4: Update optimal result
        # Current window is valid (distinct_count <= k)
        max_length = max(max_length, right - left + 1)
    
    return max_length


def variable_window_template_advanced(
    arr: List[Any],
    is_valid: Callable[[Dict], bool],
    should_expand: Callable[[Dict], bool] = None
) -> Dict[str, Any]:
    """
    ADVANCED TEMPLATE: Flexible variable window with custom conditions.
    
    This template provides maximum flexibility by allowing custom condition
    functions. Use this when the basic templates don't fit your problem.
    
    Customization Points:
    - is_valid: Function to check if current window satisfies constraints
    - should_expand: Optional function to decide when to expand vs contract
    - Return dictionary with multiple results (length, sum, elements, etc.)
    
    Args:
        arr: Input array
        is_valid: Function that takes window state and returns if it's valid
        should_expand: Optional function for expansion logic
        
    Returns:
        Dictionary with optimal results
    """
    # STEP 1: Initialize window state
    left = 0
    window_state = {
        'elements': [],
        'frequency': defaultdict(int),
        'sum': 0,
        'length': 0,
        'distinct_count': 0
    }
    
    optimal_result = {
        'length': 0,
        'sum': 0,
        'start_index': -1,
        'end_index': -1,
        'elements': []
    }
    
    # STEP 2: Process each position with right pointer
    for right in range(len(arr)):
        # Add element to window
        element = arr[right]
        window_state['elements'].append(element)
        
        # Update window state
        if window_state['frequency'][element] == 0:
            window_state['distinct_count'] += 1
        window_state['frequency'][element] += 1
        window_state['sum'] += element if isinstance(element, (int, float)) else 0
        window_state['length'] = right - left + 1
        
        # STEP 3: Contract window if needed
        while left <= right and not is_valid(window_state):
            left_element = arr[left]
            
            # Remove element from window state
            window_state['frequency'][left_element] -= 1
            if window_state['frequency'][left_element] == 0:
                window_state['distinct_count'] -= 1
            window_state['sum'] -= left_element if isinstance(left_element, (int, float)) else 0
            
            # Remove from elements list and update indices
            window_state['elements'].pop(0)
            left += 1
            window_state['length'] = right - left + 1
        
        # STEP 4: Update optimal result if current window is better
        if is_valid(window_state) and window_state['length'] > optimal_result['length']:
            optimal_result.update({
                'length': window_state['length'],
                'sum': window_state['sum'],
                'start_index': left,
                'end_index': right,
                'elements': window_state['elements'].copy()
            })
    
    return optimal_result


# TEMPLATE USAGE EXAMPLES AND COMMON PATTERNS

def example_longest_subarray_sum_equals_k(arr: List[int], k: int) -> int:
    """
    Example: Find longest subarray with sum equal to k.
    
    Problem: Given an array of integers and target sum k,
    find the length of the longest contiguous subarray with sum equal to k.
    
    Template Application:
    - Use basic template with sum tracking
    - Expand when sum < k, contract when sum > k
    - Update result when sum == k
    """
    left = 0
    current_sum = 0
    max_length = 0
    
    for right in range(len(arr)):
        current_sum += arr[right]
        
        # Contract window if sum exceeds target
        while current_sum > k and left <= right:
            current_sum -= arr[left]
            left += 1
        
        # Update result if sum equals target
        if current_sum == k:
            max_length = max(max_length, right - left + 1)
    
    return max_length


def example_longest_substring_k_distinct(s: str, k: int) -> int:
    """
    Example: Longest substring with at most k distinct characters.
    
    Template Application:
    - Use frequency template
    - Track character frequencies and distinct count
    - Contract when distinct count exceeds k
    """
    return variable_window_template_with_frequency(list(s), k)


def example_minimum_window_substring(s: str, t: str) -> str:
    """
    Example: Minimum window substring containing all characters of t.
    
    Template Application:
    - Use advanced template with custom validation
    - Track required character frequencies
    - Find shortest window containing all required characters
    """
    if not s or not t:
        return ""
    
    # Count required characters
    required = defaultdict(int)
    for char in t:
        required[char] += 1
    
    def is_valid_window(window_state):
        # Check if window contains all required characters
        for char, count in required.items():
            if window_state['frequency'][char] < count:
                return False
        return True
    
    result = variable_window_template_advanced(list(s), is_valid_window)
    
    if result['length'] == 0:
        return ""
    
    return s[result['start_index']:result['end_index'] + 1]


def example_longest_substring_without_repeating(s: str) -> int:
    """
    Example: Longest substring without repeating characters.
    
    Template Application:
    - Use frequency template with k=1 (at most 1 of each character)
    - Contract when any character frequency exceeds 1
    """
    left = 0
    seen = set()
    max_length = 0
    
    for right in range(len(s)):
        # Contract window until no duplicates
        while s[right] in seen:
            seen.remove(s[left])
            left += 1
        
        # Add current character and update result
        seen.add(s[right])
        max_length = max(max_length, right - left + 1)
    
    return max_length


# PROBLEM-SOLVING CHECKLIST FOR VARIABLE WINDOW PROBLEMS

"""
STEP-BY-STEP PROBLEM SOLVING GUIDE:

1. IDENTIFY THE PATTERN:
   - Look for keywords: "longest", "shortest", "minimum", "maximum"
   - Check if window size changes based on conditions
   - Look for constraints like "at most k", "exactly k", "without repeating"
   - Verify that brute force would be O(n²) or worse

2. CHOOSE THE RIGHT TEMPLATE:
   - For sum-based problems: Use basic template
   - For frequency/distinct element problems: Use frequency template
   - For complex conditions: Use advanced template with custom functions
   - For learning: Start with basic and adapt as needed

3. DEFINE YOUR CONDITIONS:
   - What makes a window "valid"?
   - When should you expand the window?
   - When should you contract the window?
   - What constitutes an "optimal" result?

4. IMPLEMENT THE LOGIC:
   - Initialize left and right pointers
   - Set up tracking variables (sum, frequency map, etc.)
   - Implement expand logic (add element, update state)
   - Implement contract logic (remove element, update state)
   - Update optimal result when conditions are met

5. OPTIMIZE AND REFINE:
   - Ensure each element is visited at most twice (O(n) complexity)
   - Minimize space usage for tracking variables
   - Handle edge cases (empty array, no valid window)
   - Add early termination if possible

6. COMMON PATTERNS AND VARIATIONS:

   LONGEST WINDOW PROBLEMS:
   - Initialize optimal_length = 0
   - Update when window is valid: max(current_length, optimal_length)
   - Return optimal_length (or -1 if no valid window found)

   SHORTEST WINDOW PROBLEMS:
   - Initialize optimal_length = float('inf')
   - Update when window is valid: min(current_length, optimal_length)
   - Return optimal_length if != infinity, else -1

   EXACT CONDITION PROBLEMS:
   - Expand until condition is met
   - Contract to maintain exact condition
   - Update result when exact condition is satisfied

   AT MOST K PROBLEMS:
   - Expand while condition <= k
   - Contract when condition > k
   - Update result during valid states

7. DEBUGGING TIPS:
   - Print window boundaries and state at each step
   - Verify that left never exceeds right
   - Check that tracking variables are updated correctly
   - Ensure window contracts properly when condition is violated
   - Test with edge cases: empty input, no valid window, entire array is optimal

8. COMMON PITFALLS TO AVOID:
   - Don't forget to update tracking variables during contraction
   - Don't let left pointer exceed right pointer
   - Don't recalculate window properties from scratch each time
   - Don't forget to handle the case where no valid window exists
   - Don't use nested loops (should be O(n), not O(n²))
"""