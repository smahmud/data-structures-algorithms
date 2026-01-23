"""
Exception classes for sliding window operations.

This module defines custom exceptions used throughout the sliding window
pattern implementation to provide clear error messages and proper error
handling for various failure scenarios.
"""


class SlidingWindowError(Exception):
    """
    Base exception for sliding window operations.
    
    This is the parent class for all sliding window-related exceptions,
    allowing for broad exception handling when needed.
    """
    pass


class InvalidWindowSizeError(SlidingWindowError):
    """
    Raised when window size is invalid for the given array.
    
    This exception is raised when:
    - Window size is negative or zero
    - Window size exceeds array length
    - Window size is not an integer
    
    Args:
        message: Descriptive error message
        window_size: The invalid window size that caused the error
        array_length: Length of the array (if applicable)
    """
    
    def __init__(self, message: str, window_size: int = None, array_length: int = None):
        super().__init__(message)
        self.window_size = window_size
        self.array_length = array_length


class InvalidInputError(SlidingWindowError):
    """
    Raised when input parameters are invalid.
    
    This exception is raised when:
    - Input array is None or has invalid type
    - Condition function is not callable
    - Target parameter has invalid type or value
    - Other input validation failures
    
    Args:
        message: Descriptive error message
        parameter_name: Name of the invalid parameter
        parameter_value: The invalid value that caused the error
    """
    
    def __init__(self, message: str, parameter_name: str = None, parameter_value = None):
        super().__init__(message)
        self.parameter_name = parameter_name
        self.parameter_value = parameter_value