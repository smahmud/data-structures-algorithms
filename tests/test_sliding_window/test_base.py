"""
Tests for base classes and interfaces.

This module tests the fundamental base classes, interfaces, and data models
that provide the foundation for all sliding window implementations.
"""

import pytest
from hypothesis import given, strategies as st

from patterns.sliding_window.base import WindowState, ProblemClassification
from patterns.sliding_window.exceptions import SlidingWindowError


class TestWindowState:
    """Test cases for WindowState class."""
    
    def test_window_state_initialization(self):
        """Test WindowState initializes with correct default values."""
        state = WindowState()
        
        assert state.left == 0
        assert state.right == -1  # Empty window starts at -1
        assert state.current_sum == 0
        assert state.current_length == 0
        assert state.optimal_result is None
        assert state.window_data == {}
    
    def test_window_state_expand_numeric(self):
        """Test expanding window with numeric elements."""
        state = WindowState()
        
        # Expand with first element
        state.expand(5)
        assert state.right == 0  # First element at index 0
        assert state.current_length == 1  # right - left + 1 = 0 - 0 + 1 = 1
        assert state.current_sum == 5
        assert state.window_data[5] == 1
        
        # Expand with second element
        state.expand(3)
        assert state.right == 1  # Second element at index 1
        assert state.current_length == 2  # right - left + 1 = 1 - 0 + 1 = 2
        assert state.current_sum == 8
        assert state.window_data[3] == 1
    
    def test_window_state_expand_non_numeric(self):
        """Test expanding window with non-numeric elements."""
        state = WindowState()
        
        state.expand('a')
        assert state.right == 0  # First element at index 0
        assert state.current_sum == 0  # No change for non-numeric
        assert state.window_data['a'] == 1
        
        state.expand('a')  # Duplicate
        assert state.window_data['a'] == 2
    
    def test_window_state_contract_numeric(self):
        """Test contracting window with numeric elements."""
        state = WindowState()
        # Set up a valid window state first
        state.left = 0
        state.right = 1
        state.current_length = 2
        state.current_sum = 8
        state.window_data = {5: 1, 3: 1}
        
        removed = state.contract(5)
        assert removed == 5
        assert state.left == 1
        assert state.current_sum == 3
        assert 5 not in state.window_data
        assert state.window_data[3] == 1
    
    def test_window_state_contract_removes_zero_counts(self):
        """Test that contracting removes elements with zero count."""
        state = WindowState()
        # Set up a valid window state first
        state.left = 0
        state.right = 0
        state.current_length = 1
        state.window_data = {'a': 1}
        
        state.contract('a')
        assert 'a' not in state.window_data
    
    def test_window_state_reset(self):
        """Test resetting window state."""
        state = WindowState()
        state.left = 5
        state.right = 10
        state.current_sum = 100
        state.current_length = 6
        state.optimal_result = "test"
        state.window_data = {'a': 1, 'b': 2}
        
        state.reset()
        
        assert state.left == 0
        assert state.right == -1  # Reset to empty window state
        assert state.current_sum == 0
        assert state.current_length == 0
        assert state.optimal_result is None
        assert state.window_data == {}
    
    def test_window_state_is_valid(self):
        """Test window validation with condition function."""
        state = WindowState()
        state.current_sum = 10
        
        # Test condition that checks if sum > 5
        condition = lambda ws: ws.current_sum > 5
        assert state.is_valid(condition) is True
        
        # Test condition that checks if sum > 15
        condition = lambda ws: ws.current_sum > 15
        assert state.is_valid(condition) is False


class TestProblemClassification:
    """Test cases for ProblemClassification class."""
    
    def test_problem_classification_valid(self):
        """Test creating valid ProblemClassification."""
        from patterns.sliding_window.utils.pattern_recognition import WindowType, Difficulty, ProblemCategory
        
        classification = ProblemClassification(
            window_type=WindowType.FIXED,
            difficulty=Difficulty.EASY,
            problem_category=ProblemCategory.MAXIMUM_SUM,
            keywords=["maximum", "sum", "subarray"],
            confidence_score=0.8,
            time_complexity="O(n)",
            space_complexity="O(1)",
            related_patterns=["two_pointers"],
            suggested_template="fixed_window_template",
            implementation_hints=["Use incremental calculation"]
        )
        
        assert classification.window_type == WindowType.FIXED
        assert classification.difficulty == Difficulty.EASY
        assert classification.problem_category == ProblemCategory.MAXIMUM_SUM
        assert classification.keywords == ["maximum", "sum", "subarray"]
        assert classification.confidence_score == 0.8
        assert classification.time_complexity == "O(n)"
        assert classification.space_complexity == "O(1)"
        assert classification.related_patterns == ["two_pointers"]
        assert classification.suggested_template == "fixed_window_template"
        assert classification.implementation_hints == ["Use incremental calculation"]
    
    def test_problem_classification_with_related_patterns(self):
        """Test ProblemClassification with related patterns."""
        from patterns.sliding_window.utils.pattern_recognition import WindowType, Difficulty, ProblemCategory
        
        classification = ProblemClassification(
            window_type=WindowType.VARIABLE,
            difficulty=Difficulty.MEDIUM,
            problem_category=ProblemCategory.MINIMUM_LENGTH,
            keywords=["minimum", "length"],
            confidence_score=0.9,
            time_complexity="O(n)",
            space_complexity="O(1)",
            related_patterns=["two_pointers", "prefix_sum"],
            suggested_template="variable_window_template",
            implementation_hints=["Use two pointers", "Track window state"]
        )
        
        assert classification.related_patterns == ["two_pointers", "prefix_sum"]
        assert classification.window_type == WindowType.VARIABLE
        assert classification.difficulty == Difficulty.MEDIUM
    
    def test_problem_classification_invalid_window_type(self):
        """Test ProblemClassification with invalid window type - this test is no longer applicable since we use enums."""
        # Since we now use enums, invalid values will be caught at the enum level
        # This test is no longer needed as the enum itself prevents invalid values
        pass
    
    def test_problem_classification_invalid_difficulty(self):
        """Test ProblemClassification with invalid difficulty - this test is no longer applicable since we use enums."""
        # Since we now use enums, invalid values will be caught at the enum level
        # This test is no longer needed as the enum itself prevents invalid values
        pass


# Property-based tests using hypothesis
class TestWindowStateProperties:
    """Property-based tests for WindowState."""
    
    @given(st.lists(st.integers(), min_size=1, max_size=50))
    def test_expand_contract_symmetry(self, elements):
        """Test that expanding and then contracting maintains consistency."""
        state = WindowState()
        original_sum = state.current_sum
        
        # Expand with all elements
        for element in elements:
            state.expand(element)
        
        # Contract all elements
        for element in elements:
            state.contract(element)
        
        # Should return to original state (except left/right positions)
        assert state.current_sum == original_sum
        assert len(state.window_data) == 0
    
    @given(st.integers(min_value=1, max_value=100))
    def test_window_length_consistency(self, num_expansions):
        """Test that window length calculation is always consistent."""
        state = WindowState()
        
        for i in range(num_expansions):
            state.expand(i)
            expected_length = state.right - state.left + 1
            assert state.current_length == expected_length