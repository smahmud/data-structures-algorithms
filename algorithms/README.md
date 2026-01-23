# Algorithms

This module contains implementations of fundamental algorithms in Python.

## Available Algorithms

### Searching
- **Binary Search** - O(log n) search in sorted arrays
- **Linear Search** - O(n) search in unsorted arrays
- **Depth-First Search (DFS)** - Graph/tree traversal
- **Breadth-First Search (BFS)** - Graph/tree traversal

### Sorting
- **Bubble Sort** - O(n²) comparison-based sorting
- **Selection Sort** - O(n²) comparison-based sorting
- **Insertion Sort** - O(n²) adaptive sorting
- **Merge Sort** - O(n log n) divide-and-conquer sorting
- **Quick Sort** - O(n log n) average case sorting
- **Heap Sort** - O(n log n) heap-based sorting

### Advanced Topics
- **Recursion** - Recursive problem solving techniques
- **Dynamic Programming** - Optimization through memoization
- **Greedy Algorithms** - Local optimization strategies

## Usage

Each algorithm is implemented as a separate module:

```python
from algorithms.searching.binary_search import binary_search
from algorithms.sorting.merge_sort import merge_sort
```

## Implementation Notes

All algorithms include:
- Time and space complexity analysis
- Clear documentation and examples
- Edge case handling
- Performance benchmarks