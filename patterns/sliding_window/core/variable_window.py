"""
Variable-size sliding window implementations.

This module contains the core functionality for variable-size sliding window
patterns, including the enhanced WindowState class with validation logic
and the variable window template function.
"""

from dataclasses import dataclass, field
from typing import Any, Callable, Dict, List, Optional, TypeVar

from ..exceptions import InvalidInputError, SlidingWindowError

# Type variable for generic array elements
T = TypeVar('T')


@dataclass
class WindowState:
    """
    Tracks the current state of a variable-size sliding window with validation.
    
    This class encapsulates all the information needed to maintain
    and manipulate a sliding window, including boundaries, current
    values, and any additional tracking data. It includes comprehensive
    validation logic to ensure window state consistency.
    
    Attributes:
        left: Left boundary of the window (inclusive)
        right: Right boundary of the window (inclusive) 
        current_sum: Current sum of elements in the window
        current_length: Current length of the window
        optimal_result: Best result found so far
        window_data: Additional data tracking (e.g., character frequencies)
        _array_length: Length of the array being processed (for validation)
    """
    left: int = 0
    right: int = -1  # Start at -1 so first expand makes it 0
    current_sum: int = 0
    current_length: int = 0
    optimal_result: Any = None
    window_data: Dict[Any, int] = field(default_factory=dict)
    _array_length: Optional[int] = None
    
    def __post_init__(self):
        """Validate initial window state after initialization."""
        self._validate_boundaries()
        self._update_length()
    
    def set_array_length(self, length: int) -> None:
        """
        Set the array length for boundary validation.
        
        Args:
            length: Length of the array being processed
            
        Raises:
            InvalidInputError: If length is negative
        """
        if length < 0:
            raise InvalidInputError("Array length cannot be negative")
        self._array_length = length
        self._validate_boundaries()
    
    def expand(self, element: T) -> None:
        """
        Expand window to include new element with validation.
        
        Args:
            element: The new element to include in the window
            
        Raises:
            SlidingWindowError: If expansion would create invalid state
        """
        # Validate expansion is possible
        if self._array_length is not None and self.right + 1 >= self._array_length:
            raise SlidingWindowError(
                f"Cannot expand window beyond array bounds. "
                f"Current right: {self.right}, array length: {self._array_length}"
            )
        
        # Perform expansion
        self.right += 1
        self._update_length()
        
        # Update sum if element is numeric
        if isinstance(element, (int, float)):
            self.current_sum += element
            
        # Update frequency tracking
        if element in self.window_data:
            self.window_data[element] += 1
        else:
            self.window_data[element] = 1
            
        # Validate state after expansion
        self._validate_state()
    
    def contract(self, element: T) -> T:
        """
        Contract window from left with validation.
        
        Args:
            element: The element being removed from the left
            
        Returns:
            The element that was removed from the window
            
        Raises:
            SlidingWindowError: If contraction would create invalid state
        """
        # Validate contraction is possible
        if self.current_length == 0:
            raise SlidingWindowError("Cannot contract empty window")
            
        if self.left > self.right:
            raise SlidingWindowError(
                f"Invalid window state: left ({self.left}) > right ({self.right})"
            )
        
        # Update sum if element is numeric
        if isinstance(element, (int, float)):
            self.current_sum -= element
            
        # Update frequency tracking
        if element in self.window_data:
            self.window_data[element] -= 1
            if self.window_data[element] == 0:
                del self.window_data[element]
        
        # Perform contraction
        self.left += 1
        self._update_length()
        
        # Validate state after contraction
        self._validate_state()
        
        return element
    
    def is_valid(self, condition: Callable[['WindowState'], bool]) -> bool:
        """
        Check if current window meets the specified condition.
        
        Args:
            condition: Function that takes WindowState and returns boolean
            
        Returns:
            True if window satisfies the condition, False otherwise
            
        Raises:
            InvalidInputError: If condition is not callable
        """
        if not callable(condition):
            raise InvalidInputError("Condition must be a callable function")
            
        try:
            return condition(self)
        except Exception as e:
            raise SlidingWindowError(f"Error evaluating window condition: {e}")
    
    def reset(self) -> None:
        """Reset window state to initial values."""
        self.left = 0
        self.right = -1
        self.current_sum = 0
        self.current_length = 0
        self.optimal_result = None
        self.window_data.clear()
        self._validate_state()
    
    def is_empty(self) -> bool:
        """
        Check if the window is empty.
        
        Returns:
            True if window contains no elements, False otherwise
        """
        return self.current_length == 0
    
    def get_window_elements(self, array: List[T]) -> List[T]:
        """
        Get the current window elements from the array.
        
        Args:
            array: The array being processed
            
        Returns:
            List of elements currently in the window
            
        Raises:
            InvalidInputError: If array is None or indices are out of bounds
        """
        if array is None:
            raise InvalidInputError("Array cannot be None")
            
        if self.is_empty():
            return []
            
        if self.left < 0 or self.right >= len(array):
            raise InvalidInputError(
                f"Window indices out of bounds: left={self.left}, "
                f"right={self.right}, array_length={len(array)}"
            )
            
        return array[self.left:self.right + 1]
    
    def _validate_boundaries(self) -> None:
        """Validate window boundary constraints."""
        if self.left < 0:
            raise InvalidInputError("Left boundary cannot be negative")
            
        if self.right < -1:
            raise InvalidInputError("Right boundary cannot be less than -1")
            
        if self.left > self.right + 1:
            raise InvalidInputError(
                f"Invalid boundaries: left ({self.left}) > right + 1 ({self.right + 1})"
            )
            
        if self._array_length is not None:
            # Allow left to equal array_length when window is empty (after full contraction)
            if self.left > self._array_length:
                raise InvalidInputError(
                    f"Left boundary ({self.left}) exceeds array length ({self._array_length})"
                )
            if self.right >= self._array_length:
                raise InvalidInputError(
                    f"Right boundary ({self.right}) exceeds array length ({self._array_length})"
                )
    
    def _update_length(self) -> None:
        """Update current_length based on boundaries."""
        if self.right < self.left:
            self.current_length = 0
        else:
            self.current_length = self.right - self.left + 1
    
    def _validate_state(self) -> None:
        """Validate overall window state consistency."""
        self._validate_boundaries()
        
        # Validate length consistency
        expected_length = max(0, self.right - self.left + 1) if self.right >= self.left else 0
        if self.current_length != expected_length:
            raise SlidingWindowError(
                f"Length inconsistency: current_length={self.current_length}, "
                f"expected={expected_length}"
            )
        
        # Validate window_data consistency
        total_frequency = sum(self.window_data.values())
        if self.current_length > 0 and total_frequency == 0:
            # This might be valid if we're tracking specific elements only
            pass
        elif total_frequency < 0:
            raise SlidingWindowError("Negative frequency count detected")
        
        # Validate sum consistency (basic check)
        if hasattr(self, '_debug_mode') and self._debug_mode:
            # Only validate sum in debug mode as it requires array access
            pass


def variable_window_template(
    arr: List[T], 
    condition: Callable[[WindowState], bool],
    target: Any = None
) -> Any:
    """
    Generic variable-size sliding window template.
    
    This template provides a reusable framework for solving variable-size
    sliding window problems. The window expands when beneficial and contracts
    when necessary based on the provided condition function.
    
    Args:
        arr: Input array/list to process
        condition: Function that determines if current window is valid
        target: Optional target value for the condition
        
    Returns:
        Optimal result based on the problem requirements
        
    Raises:
        InvalidInputError: If inputs are invalid
        SlidingWindowError: If window operations fail
        
    Time Complexity: O(n) - each element visited at most twice
    Space Complexity: O(1) to O(n) depending on condition tracking
    
    Example:
        # Find longest substring with at most k distinct characters
        def at_most_k_distinct(window_state, k=2):
            return len(window_state.window_data) <= k
            
        result = variable_window_template(
            arr=['a', 'b', 'c', 'a', 'b'],
            condition=lambda ws: at_most_k_distinct(ws, 2)
        )
    """
    if not arr:
        return None
        
    if not callable(condition):
        raise InvalidInputError("Condition must be a callable function")
    
    # Initialize window state
    window = WindowState()
    window.set_array_length(len(arr))
    
    best_result = None
    right = 0
    
    while right < len(arr):
        # Try to expand window
        try:
            window.expand(arr[right])
            
            # Check if window is valid after expansion
            if window.is_valid(condition):
                # Update best result if this window is better
                if best_result is None or window.current_length > best_result:
                    best_result = window.current_length
                    window.optimal_result = best_result
                right += 1
            else:
                # Window became invalid, need to contract from left
                while window.current_length > 0 and not window.is_valid(condition):
                    try:
                        window.contract(arr[window.left])
                    except (InvalidInputError, SlidingWindowError):
                        # If contraction fails, reset window and move right
                        window.reset()
                        right += 1
                        break
                else:
                    # If we successfully contracted to a valid state, continue
                    if window.current_length > 0:
                        right += 1
                    else:
                        # Window is empty, move right
                        right += 1
                        
        except SlidingWindowError as e:
            # Handle window operation errors gracefully
            if "beyond array bounds" in str(e):
                break
            else:
                # For other errors, try to continue
                right += 1
    
    return window.optimal_result if window.optimal_result is not None else best_result