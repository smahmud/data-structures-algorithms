"""
Pytest configuration and fixtures for sliding window tests.

This module provides shared test configuration, fixtures, and utilities
for all sliding window pattern tests, including property-based testing
setup with hypothesis.
"""

import pytest
from hypothesis import settings, Verbosity

# Configure hypothesis for property-based testing
# Minimum 100 iterations per property test as specified in design
settings.register_profile("default", max_examples=100, deadline=None)
settings.register_profile("ci", max_examples=1000, deadline=None)
settings.register_profile("debug", max_examples=10, verbosity=Verbosity.verbose)

# Use default profile
settings.load_profile("default")


@pytest.fixture
def sample_arrays():
    """Provide sample arrays for testing."""
    return {
        "empty": [],
        "single": [5],
        "small": [1, 2, 3, 4, 5],
        "medium": list(range(1, 21)),  # [1, 2, ..., 20]
        "large": list(range(1, 101)),  # [1, 2, ..., 100]
        "negative": [-5, -2, -8, -1, -4],
        "mixed": [-2, 1, -3, 4, -1, 2, 1, -5, 4],
        "duplicates": [1, 1, 2, 2, 3, 3, 4, 4],
    }


@pytest.fixture
def window_sizes():
    """Provide various window sizes for testing."""
    return {
        "small": [1, 2, 3],
        "medium": [5, 10],
        "large": [20, 50],
    }


@pytest.fixture
def invalid_inputs():
    """Provide invalid inputs for error testing."""
    return {
        "negative_window": -1,
        "zero_window": 0,
        "oversized_window": 1000,
        "none_array": None,
        "string_window": "invalid",
        "float_window": 3.5,
    }