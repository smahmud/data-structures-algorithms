# Algorithmic Patterns

This module contains implementations of common algorithmic patterns and problem-solving techniques.

## Available Patterns

### Sliding Window
- **Fixed Size Window** - Process subarrays of fixed length
- **Variable Size Window** - Dynamic window expansion/contraction
- **Two Pointers** - Efficient array/string processing

### Two Pointers
- **Opposite Ends** - Start from both ends, move inward
- **Same Direction** - Fast and slow pointer techniques
- **Cycle Detection** - Floyd's algorithm for linked lists

### Divide and Conquer
- **Binary Search Variants** - Search space reduction
- **Merge Operations** - Combining sorted sequences
- **Tree Traversals** - Recursive tree processing

### Backtracking
- **Permutations** - Generate all possible arrangements
- **Combinations** - Generate all possible selections
- **Constraint Satisfaction** - N-Queens, Sudoku solving
- **Path Finding** - Maze solving, graph paths

## Usage

Each pattern is implemented with multiple examples:

```python
from patterns.sliding_window import max_sum_subarray
from patterns.two_pointers import two_sum_sorted
from patterns.backtracking import generate_permutations
```

## Implementation Notes

Pattern implementations focus on:
- Template-based approaches
- Multiple problem variations
- Clear problem-to-pattern mapping
- Interview-style problem solving