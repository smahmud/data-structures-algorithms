# Sliding Window Pattern

A comprehensive implementation of the sliding window algorithmic pattern for Python developers. This module serves as both a learning resource and interview preparation tool, providing clean implementations, educational content, and practical examples.

## Table of Contents

1. [Core Concept](#1-core-concept)
2. [Templates and Variations](#2-templates-and-variations)
3. [Fixed-Size Deep Dive](#3-fixed-size-deep-dive)
4. [Variable-Size Deep Dive](#4-variable-size-deep-dive)
5. [Practice Problems](#5-practice-problems)
6. [Summary and References](#6-summary-and-references)

---

## 1. Core Concept

### What is the Sliding Window Pattern?

The sliding window pattern is like a **train window** moving across a landscape. Instead of stopping at every point to examine the entire view (which would be inefficient), the window slides smoothly, adding new scenery on one side while removing what's no longer visible on the other.

```python
# Inefficient approach - O(n²)
def max_sum_brute_force(arr, k):
    max_sum = float('-inf')
    for i in range(len(arr) - k + 1):
        current_sum = sum(arr[i:i+k])  # Recalculates entire window
        max_sum = max(max_sum, current_sum)
    return max_sum

# Sliding window approach - O(n)
def max_sum_sliding_window(arr, k):
    window_sum = sum(arr[:k])  # Calculate first window
    max_sum = window_sum
    
    for i in range(k, len(arr)):
        window_sum = window_sum - arr[i-k] + arr[i]  # Slide the window
        max_sum = max(max_sum, window_sum)
    
    return max_sum
```

### When to Use Sliding Window

**Problem Indicators:**
- **Contiguous subarrays/substrings**: Problems involving consecutive elements
- **Optimization keywords**: "maximum", "minimum", "longest", "shortest"
- **Fixed or bounded size**: Window size is constant or has constraints
- **Sequential processing**: Elements are processed in order

**Common Keywords:**
- "subarray", "substring", "contiguous"
- "window", "range", "interval"
- "maximum sum", "minimum length", "longest substring"
- "k elements", "at most k", "exactly k"

### Pattern Recognition Guide

```python
from patterns.sliding_window.utils.pattern_recognition import PatternRecognizer

# Analyze problem descriptions
recognizer = PatternRecognizer()

problem1 = "Find the maximum sum of any contiguous subarray of size k"
if recognizer.is_sliding_window_problem(problem1):
    approach = recognizer.suggest_approach(problem1)
    print(f"Window type: {approach['window_type']}")  # "fixed"
    print(f"Strategy: {approach['strategy']}")

problem2 = "Find the longest substring with at most k distinct characters"
if recognizer.is_sliding_window_problem(problem2):
    approach = recognizer.suggest_approach(problem2)
    print(f"Window type: {approach['window_type']}")  # "variable"
```

---

## 2. Templates and Variations

### Fixed-Size Window Template

Use when the window size remains constant throughout the algorithm:

```python
from patterns.sliding_window.templates.fixed_template import fixed_window_template_basic

def solve_fixed_window(arr, k, operation):
    """
    Generic template for fixed-size sliding window problems.
    
    Args:
        arr: Input array
        k: Window size (constant)
        operation: Function to apply to each window
    
    Returns:
        Result based on operation (max, min, sum, etc.)
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    if not arr or k <= 0 or k > len(arr):
        return None
    
    # Step 1: Calculate first window
    window_result = operation(arr[:k])
    best_result = window_result
    
    # Step 2: Slide the window
    for i in range(k, len(arr)):
        # Remove element going out of window: arr[i-k]
        # Add element coming into window: arr[i]
        window_result = update_window(window_result, arr[i-k], arr[i])
        best_result = optimize(best_result, window_result)
    
    return best_result

# Usage examples:
max_sum = solve_fixed_window(arr, k, sum)  # Maximum sum subarray
max_avg = solve_fixed_window(arr, k, lambda x: sum(x)/len(x))  # Maximum average
```

### Variable-Size Window Template

Use when the window size changes based on conditions:

```python
from patterns.sliding_window.templates.variable_template import variable_window_template_basic

def solve_variable_window(arr, condition, target):
    """
    Generic template for variable-size sliding window problems.
    
    Args:
        arr: Input array
        condition: Function to check window validity
        target: Target value or condition parameter
    
    Returns:
        Optimal window result (length, sum, etc.)
    
    Time Complexity: O(n)
    Space Complexity: O(1) to O(n) depending on condition tracking
    """
    left = 0
    best_result = initialize_result()
    window_state = {}  # Track window contents
    
    for right in range(len(arr)):
        # Step 1: Expand window - add arr[right]
        add_to_window(window_state, arr[right])
        
        # Step 2: Contract window while condition is violated
        while not condition(window_state, target):
            remove_from_window(window_state, arr[left])
            left += 1
        
        # Step 3: Update result with current valid window
        current_result = calculate_result(window_state, left, right)
        best_result = optimize(best_result, current_result)
    
    return best_result

# Usage examples:
longest_length = solve_variable_window(arr, sum_condition, target_sum)
min_length = solve_variable_window(arr, contains_condition, required_chars)
```

### Two-Pointer Technique

The sliding window pattern is a specialized form of the two-pointer technique:

```python
def two_pointer_sliding_window(arr, condition):
    """
    Two-pointer implementation of sliding window.
    
    Key insight: Both pointers move in the same direction (left to right),
    but at different speeds based on the condition.
    """
    left = 0  # Left boundary of window
    
    for right in range(len(arr)):  # Right boundary expands
        # Expand window by including arr[right]
        
        while condition_violated(left, right):
            # Contract window by moving left pointer
            left += 1
        
        # Process valid window [left, right]
        process_window(left, right)
```

---

## 3. Fixed-Size Deep Dive

Fixed-size sliding window problems maintain a constant window size throughout the algorithm execution.

### Core Implementation

```python
from patterns.sliding_window.core.fixed_window import fixed_window_template

# Generic template with custom operations
result = fixed_window_template(
    arr=[1, 2, 3, 4, 5], 
    k=3, 
    operation=sum  # Can be any function: max, min, custom
)

# Specialized functions for common operations
from patterns.sliding_window.core.fixed_window import (
    fixed_window_sum,
    fixed_window_average,
    fixed_window_max,
    fixed_window_min
)

max_sum = fixed_window_sum([1, 2, 3, 4, 5], k=3)      # 12 (3+4+5)
max_avg = fixed_window_average([1, 2, 3, 4, 5], k=3)  # 4.0 ((3+4+5)/3)
```

### Example: Maximum Average Subarray I (LeetCode 643)

**Problem:** Find the contiguous subarray of length k with the maximum average.

```python
from patterns.sliding_window.examples.easy import MaximumAverageSubarray

solver = MaximumAverageSubarray()

# Example: nums = [1,12,-5,-6,50,3], k = 4
nums = [1, 12, -5, -6, 50, 3]
k = 4

# Brute force approach - O(n*k)
brute_result = solver.brute_force_solution(nums, k)

# Sliding window approach - O(n)
optimized_result = solver.sliding_window_solution(nums, k)

# Template-based approach
template_result = solver.template_based_solution(nums, k)

print(f"Maximum average: {optimized_result}")  # 12.75

# Get detailed step-by-step explanation
details = solver.sliding_window_with_details(nums, k)
print(f"Best window: {details['subarray']}")
print(f"Window sum: {details['sum']}")
print(f"Average: {details['average']}")
```

### Step-by-Step Walkthrough

```python
# Array: [1, 12, -5, -6, 50, 3], k = 4
# Goal: Find maximum average of any 4 consecutive elements

# Step 1: Calculate first window sum
window_sum = 1 + 12 + (-5) + (-6) = 2
max_sum = 2

# Step 2: Slide window right
# Remove arr[0]=1, add arr[4]=50
window_sum = 2 - 1 + 50 = 51  # [12, -5, -6, 50]
max_sum = max(2, 51) = 51

# Step 3: Slide window right  
# Remove arr[1]=12, add arr[5]=3
window_sum = 51 - 12 + 3 = 42  # [-5, -6, 50, 3]
max_sum = max(51, 42) = 51

# Result: max_average = 51 / 4 = 12.75
```

### More Fixed-Window Examples

```python
# Maximum Sum Subarray of Size K
from patterns.sliding_window.examples.easy import MaximumSumSubarray
solver = MaximumSumSubarray()
max_sum = solver.solve([2, 1, 5, 1, 3, 2], k=3)  # 9 (5+1+3)

# Subarray Averages of Size K
from patterns.sliding_window.examples.easy import SubarrayAverages  
solver = SubarrayAverages()
averages = solver.solve([1, 12, -5, -6, 50, 3], k=4)
# [0.5, 12.75, 10.5] - averages of each window
```

---

## 4. Variable-Size Deep Dive

Variable-size sliding window problems adjust the window size dynamically based on conditions.

### Core Implementation

```python
from patterns.sliding_window.core.variable_window import (
    WindowState, 
    variable_window_template
)

# Create window state to track contents
window = WindowState()

# Generic template with custom condition
result = variable_window_template(
    arr=[1, 2, 1, 2, 3], 
    condition=lambda state: len(state.window_data) <= 2,  # At most 2 distinct elements
)
```

### Window State Management

```python
# WindowState tracks window contents and metadata
window = WindowState()

# Expand window by adding elements
window.expand(element=1)  # Add element to right side
window.expand(element=2)

# Contract window by removing from left
removed = window.contract(element=1)  # Remove leftmost element

# Check window validity
is_valid = window.is_valid(condition_function)

# Access window properties
print(f"Window length: {window.current_length}")
print(f"Window sum: {window.current_sum}")
print(f"Element frequencies: {window.window_data}")
```

### Example: Longest Substring Without Repeating Characters

**Problem:** Find the length of the longest substring without repeating characters.

```python
from patterns.sliding_window.examples.medium import LongestSubstringWithoutRepeating

solver = LongestSubstringWithoutRepeating()
s = "abcabcbb"

# Multiple solution approaches
brute_force = solver.brute_force_solution(s)        # O(n³)
set_approach = solver.sliding_window_solution_set(s)  # O(n) with set
map_approach = solver.sliding_window_solution_map(s)  # O(n) with hashmap

print(f"Longest length: {set_approach}")  # 3 ("abc")

# Get detailed information
details = solver.sliding_window_with_details(s)
print(f"Substring: '{details['substring']}'")
print(f"Start index: {details['start_index']}")
print(f"End index: {details['end_index']}")
```

### Step-by-Step Walkthrough

```python
# String: "abcabcbb"
# Goal: Find longest substring without repeating characters

# Window expansion and contraction:
# Step 1: "" -> "a" (length 1, no repeats)
# Step 2: "a" -> "ab" (length 2, no repeats)  
# Step 3: "ab" -> "abc" (length 3, no repeats) ✓ Best so far
# Step 4: "abc" -> "abca" (repeat 'a' detected!)
#         Contract: "bca" (length 3, no repeats)
# Step 5: "bca" -> "bcab" (repeat 'b' detected!)
#         Contract: "cab" (length 3, no repeats)
# Continue until end...

# Result: Maximum length = 3
```

### Character Frequency Tracking

```python
def longest_substring_k_distinct(s, k):
    """Find longest substring with at most k distinct characters."""
    char_count = {}  # Track character frequencies
    left = 0
    max_length = 0
    
    for right in range(len(s)):
        # Expand: Add character to window
        char = s[right]
        char_count[char] = char_count.get(char, 0) + 1
        
        # Contract: Remove characters while > k distinct
        while len(char_count) > k:
            left_char = s[left]
            char_count[left_char] -= 1
            if char_count[left_char] == 0:
                del char_count[left_char]
            left += 1
        
        # Update maximum length
        max_length = max(max_length, right - left + 1)
    
    return max_length
```

### More Variable-Window Examples

```python
# Longest Subarray with Sum K (positive numbers)
from patterns.sliding_window.examples.easy import LongestSubarraySumK
solver = LongestSubarraySumK()
length = solver.solve([1, 2, 1, 2, 1], k=4)  # 3 ([2,1,1] or [1,2,1])

# Minimum Size Subarray Sum
from patterns.sliding_window.examples.easy import MinimumSizeSubarraySum
solver = MinimumSizeSubarraySum()
min_len = solver.solve([2, 1, 2, 4, 3, 1], target=7)  # 2 ([4,3])

# Fruit Into Baskets (at most 2 types)
from patterns.sliding_window.examples.medium import FruitIntoBaskets
solver = FruitIntoBaskets()
max_fruits = solver.solve([1, 2, 3, 2, 2])  # 4 ([2,3,2,2])
```

---

## 5. Practice Problems

### Easy Problems (Fixed & Variable Windows)

#### Fixed-Size Window Problems

1. **Maximum Average Subarray I** - Find contiguous subarray of length k with maximum average
2. **Maximum Sum Subarray** - Find contiguous subarray of length k with maximum sum  
3. **Subarray Averages** - Calculate average of all subarrays of length k

#### Variable-Size Window Problems

4. **Longest Subarray Sum K** - Find longest contiguous subarray with sum equal to k
5. **Longest Substring K Distinct** - Find longest substring with at most k distinct characters
6. **Minimum Size Subarray Sum** - Find minimum length subarray with sum ≥ target

### Medium Problems (Advanced Variable Windows)

7. **Longest Substring Without Repeating** - Find longest substring with all unique characters
8. **Fruit Into Baskets** - Collect maximum fruits with at most 2 basket types
9. **Permutation in String** - Check if string contains permutation of pattern

### Hard Problems (Complex Conditions)

10. **Minimum Window Substring** - Find minimum window containing all characters of pattern
11. **Sliding Window Maximum** - Find maximum element in each window of size k

### Problem Organization

```python
# Import by difficulty level
from patterns.sliding_window.examples.easy import (
    MaximumAverageSubarray,
    MaximumSumSubarray, 
    SubarrayAverages,
    LongestSubarraySumK,
    LongestSubstringKDistinct,
    MinimumSizeSubarraySum
)

from patterns.sliding_window.examples.medium import (
    LongestSubstringWithoutRepeating,
    FruitIntoBaskets,
    PermutationInString
)

from patterns.sliding_window.examples.hard import (
    MinimumWindowSubstring,
    SlidingWindowMaximum
)

# Each problem provides:
# - Multiple solution approaches (brute force + optimized)
# - Detailed explanations and complexity analysis
# - Step-by-step walkthroughs with examples
# - Edge case handling and validation
```

### Solution Comparison

```python
# Compare different approaches for educational purposes
solver = LongestSubstringWithoutRepeating()
s = "abcabcbb"

comparison = solver.compare_solutions(s)
print(f"All solutions match: {comparison['all_match']}")
print(f"Brute force time: {comparison['brute_force_time']}")
print(f"Optimized time: {comparison['sliding_window_time']}")
print(f"Speedup: {comparison['speedup_factor']}x")
```

---

## 6. Summary and References

### Pattern Recognition Checklist

**Use Sliding Window When:**
- ✅ Problem involves contiguous subarrays/substrings
- ✅ Looking for optimization (max, min, longest, shortest)
- ✅ Window size is fixed or has bounded constraints
- ✅ Elements are processed sequentially
- ✅ Brute force would be O(n²) or worse

**Choose Fixed Window When:**
- Window size is constant (given k)
- All windows have same size
- Examples: "subarray of length k", "every k elements"

**Choose Variable Window When:**
- Window size changes based on conditions
- Looking for optimal window size
- Examples: "at most k distinct", "sum ≥ target", "without repeating"

### Template Quick Reference

```python
# Fixed Window Template
def fixed_window_pattern(arr, k):
    window_sum = sum(arr[:k])
    result = window_sum
    
    for i in range(k, len(arr)):
        window_sum = window_sum - arr[i-k] + arr[i]
        result = optimize(result, window_sum)
    
    return result

# Variable Window Template  
def variable_window_pattern(arr, condition):
    left = 0
    result = initialize()
    
    for right in range(len(arr)):
        add_to_window(arr[right])
        
        while condition_violated():
            remove_from_window(arr[left])
            left += 1
            
        result = optimize(result, current_window())
    
    return result
```

### Time Complexity Analysis

| Approach | Time Complexity | Space Complexity | Use Case |
|----------|----------------|------------------|----------|
| Brute Force | O(n²) to O(n³) | O(1) | Small inputs, verification |
| Fixed Window | O(n) | O(1) | Constant window size |
| Variable Window | O(n) | O(1) to O(k) | Dynamic window size |
| With Frequency Map | O(n) | O(k) | Character/element tracking |

### Related Patterns and Techniques

**Similar Patterns:**
- **Two Pointers**: More general technique, sliding window is specialized case
- **Prefix Sum**: Precompute cumulative sums for range queries
- **Monotonic Stack/Deque**: Maintain elements in sorted order within window
- **Hash Map + Sliding Window**: Track frequencies or indices within window

**Advanced Variations:**
- **Multi-dimensional Windows**: 2D arrays, matrix problems
- **Multiple Windows**: Track several windows simultaneously  
- **Sliding Window + Binary Search**: Find optimal window size
- **Sliding Window + Dynamic Programming**: Complex state transitions

### Further Reading and Practice

**LeetCode Problems:**
- Easy: 643, 1456, 1004, 1343
- Medium: 3, 159, 424, 567, 904
- Hard: 76, 239, 992, 1425

**Additional Resources:**
- [Sliding Window Technique - GeeksforGeeks](https://www.geeksforgeeks.org/window-sliding-technique/)
- [Two Pointers Technique](https://leetcode.com/articles/two-pointers-technique/)
- [String Algorithms](https://cp-algorithms.com/string/)

**Practice Platforms:**
- LeetCode: Sliding Window tag
- HackerRank: Arrays and Strings
- CodeSignal: Interview Practice

---

## Module Usage

### Quick Start

```python
# Import core functionality
from patterns.sliding_window import (
    fixed_window_template,
    variable_window_template,
    WindowState
)

# Import specific problems
from patterns.sliding_window.examples.easy import MaximumAverageSubarray
from patterns.sliding_window.examples.medium import LongestSubstringWithoutRepeating

# Import templates for custom problems
from patterns.sliding_window.templates import (
    fixed_window_template_basic,
    variable_window_template_basic
)

# Import pattern recognition utilities
from patterns.sliding_window.utils import PatternRecognizer
```

### Installation and Requirements

```bash
# This module is part of the data-structures-algorithms repository
# Requires Python 3.10+

# Install dependencies
pip install -r requirements.txt

# Run tests
pytest tests/test_sliding_window/ -v

# Run specific problem examples
python -m patterns.sliding_window.examples.easy.maximum_average_subarray
```

### Contributing

When adding new sliding window problems:

1. Follow the established class structure with `solve()`, `brute_force_solution()`, and optimized methods
2. Include comprehensive docstrings with complexity analysis
3. Add unit tests covering edge cases and solution consistency
4. Provide step-by-step explanations in comments
5. Update this README with new examples

---

*This implementation serves as both a learning resource and practical tool for mastering the sliding window pattern. Each component is designed to be educational, well-tested, and interview-ready.*