"""
Integration tests for sliding window module.

This module tests the integration between different components of the sliding
window pattern implementation, including imports, naming conventions, and
end-to-end functionality.
"""

import inspect
import pytest
from hypothesis import given, strategies as st, settings
from typing import get_type_hints

# Test imports from different levels
import patterns.sliding_window as sw_module
from patterns.sliding_window import (
    fixed_window_template,
    variable_window_template,
    WindowState,
    PatternRecognizer,
    WindowType,
    ProblemCategory,
    Difficulty
)

# Test example imports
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

# Test template imports
from patterns.sliding_window.templates import (
    fixed_window_template_basic,
    variable_window_template_basic
)


class TestModuleIntegration:
    """Test integration between different sliding window components."""
    
    def test_module_structure_and_imports(self):
        """Test that the module structure supports clean imports."""
        # Test that main module has expected attributes
        expected_attributes = [
            'fixed_window_template',
            'variable_window_template', 
            'WindowState',
            'PatternRecognizer',
            'WindowType',
            'ProblemCategory',
            'Difficulty'
        ]
        
        for attr in expected_attributes:
            assert hasattr(sw_module, attr), f"Module missing expected attribute: {attr}"
            assert getattr(sw_module, attr) is not None, f"Attribute {attr} is None"
    
    def test_core_functionality_integration(self):
        """Test that core functions work together properly."""
        # Test fixed window template
        arr = [1, 2, 3, 4, 5]
        k = 3
        result = fixed_window_template(arr, k, sum)
        assert result == 12, "Fixed window template should return maximum sum"
        
        # Test variable window template with WindowState
        window = WindowState()
        window.set_array_length(len(arr))
        
        # Test that WindowState integrates with variable template
        assert window.current_length == 0, "Initial window length should be 0"
        assert window.left == 0, "Initial left boundary should be 0"
        assert window.right == -1, "Initial right boundary should be -1"
    
    def test_pattern_recognition_integration(self):
        """Test that pattern recognition works with problem classification."""
        recognizer = PatternRecognizer()
        
        # Test fixed window problem recognition
        fixed_problem = "Find the maximum sum of any contiguous subarray of size k"
        is_sw, confidence = recognizer.is_sliding_window_problem(fixed_problem)
        assert is_sw, "Should recognize as sliding window problem"
        assert confidence > 0.5, "Should have high confidence"
        
        window_type = recognizer.get_window_type(fixed_problem)
        assert window_type == WindowType.FIXED, "Should identify as fixed window"
        
        # Test variable window problem recognition
        variable_problem = "Find the longest substring without repeating characters"
        classification = recognizer.suggest_approach(variable_problem)
        assert classification.window_type == WindowType.VARIABLE, "Should identify as variable window"
        assert classification.difficulty in [Difficulty.EASY, Difficulty.MEDIUM, Difficulty.HARD], "Should assign valid difficulty"
    
    def test_example_problems_integration(self):
        """Test that example problems integrate with core functionality."""
        # Test easy problem integration
        easy_solver = MaximumAverageSubarray()
        result = easy_solver.solve([1, 12, -5, -6, 50, 3], 4)
        assert isinstance(result, float), "Should return float result"
        
        # Test medium problem integration
        medium_solver = LongestSubstringWithoutRepeating()
        result = medium_solver.solve("abcabcbb")
        assert isinstance(result, int), "Should return integer result"
        assert result > 0, "Should return positive length"
        
        # Test hard problem integration
        hard_solver = MinimumWindowSubstring()
        result = hard_solver.solve("ADOBECODEBANC", "ABC")
        assert isinstance(result, str), "Should return string result"
    
    def test_template_integration(self):
        """Test that templates integrate with core functionality."""
        # Test fixed template
        arr = [1, 2, 3, 4, 5]
        k = 3
        
        # Should be able to use template function
        result = fixed_window_template_basic(arr, k)
        assert isinstance(result, (int, float)), "Template should return numeric result"
        
        # Test variable template
        arr = [1, 2, 1, 2, 3]
        target = 4
        
        # Should be able to use variable template
        result = variable_window_template_basic(arr, target)
        assert isinstance(result, int), "Variable template should return integer result"


class TestIntegrationProperties:
    """Property-based tests for integration functionality."""
    
    def test_naming_convention_consistency_property(self):
        """
        Feature: sliding-window-pattern, Property 6: Naming convention consistency
        
        Property: For any file, function, class, or variable in the sliding window module,
        the name should follow snake_case convention as defined by Python PEP 8.
        
        This property validates Requirements 6.2 by ensuring consistent naming conventions.
        """
        def is_snake_case(name):
            """Check if a name follows snake_case convention."""
            if not name:
                return False
            # Allow leading/trailing underscores for special methods
            clean_name = name.strip('_')
            if not clean_name:
                return True  # Just underscores is valid
            
            # Should be lowercase with underscores, no spaces or hyphens
            return clean_name.islower() and ' ' not in clean_name and '-' not in clean_name
        
        def is_pascal_case(name):
            """Check if a name follows PascalCase convention (for classes)."""
            if not name:
                return False
            # Should start with uppercase, no underscores except for special cases
            return name[0].isupper() and '_' not in name.strip('_')
        
        # Test module-level functions
        for name, obj in inspect.getmembers(sw_module):
            if inspect.isfunction(obj) and not name.startswith('_'):
                assert is_snake_case(name), f"Function name '{name}' should be snake_case"
        
        # Test classes (should be PascalCase)
        for name, obj in inspect.getmembers(sw_module):
            if inspect.isclass(obj) and not name.startswith('_'):
                assert is_pascal_case(name), f"Class name '{name}' should be PascalCase"
        
        # Test enum values (should be UPPER_CASE)
        for enum_class in [WindowType, ProblemCategory, Difficulty]:
            for member in enum_class:
                assert member.name.isupper(), f"Enum member '{member.name}' should be UPPER_CASE"
    
    def test_import_functionality_property(self):
        """
        Feature: sliding-window-pattern, Property 7: Import functionality
        
        Property: For any public function or class in the sliding window module,
        it should be importable using the patterns.sliding_window namespace
        and execute correctly in Python 3.10+.
        
        This property validates Requirements 6.3, 6.5 by ensuring proper import structure.
        """
        # Test that all public API elements are importable
        public_api = sw_module.__all__
        
        for item_name in public_api:
            # Should be able to get the item from the module
            assert hasattr(sw_module, item_name), f"Public API item '{item_name}' not found in module"
            
            item = getattr(sw_module, item_name)
            assert item is not None, f"Public API item '{item_name}' is None"
            
            # If it's a callable, it should be callable
            if callable(item):
                assert inspect.isfunction(item) or inspect.isclass(item), f"Callable '{item_name}' should be function or class"
        
        # Test that example problems can be instantiated and used
        example_classes = [
            MaximumAverageSubarray, MaximumSumSubarray, SubarrayAverages,
            LongestSubarraySumK, LongestSubstringKDistinct, MinimumSizeSubarraySum,
            LongestSubstringWithoutRepeating, FruitIntoBaskets, PermutationInString,
            MinimumWindowSubstring, SlidingWindowMaximum
        ]
        
        for cls in example_classes:
            # Should be able to instantiate
            instance = cls()
            assert hasattr(instance, 'solve'), f"Class {cls.__name__} should have solve method"
            assert callable(instance.solve), f"solve method should be callable"
            
            # Should have problem info
            assert hasattr(instance, 'get_problem_info'), f"Class {cls.__name__} should have get_problem_info method"
            info = instance.get_problem_info()
            assert isinstance(info, dict), "Problem info should be a dictionary"
    
    @settings(max_examples=50, deadline=None)
    @given(st.text(min_size=10, max_size=200))
    def test_pattern_recognition_robustness_property(self, problem_text):
        """
        Feature: sliding-window-pattern, Property: Pattern recognition robustness
        
        Property: For any text input, the pattern recognition system should
        handle it gracefully without errors and return valid classifications.
        
        This validates the robustness of the pattern recognition system.
        """
        recognizer = PatternRecognizer()
        
        try:
            # Should not raise exceptions for any input
            is_sw, confidence = recognizer.is_sliding_window_problem(problem_text)
            
            # Results should be valid
            assert isinstance(is_sw, bool), "is_sliding_window should return boolean"
            assert isinstance(confidence, float), "confidence should return float"
            assert 0.0 <= confidence <= 1.0, "confidence should be between 0.0 and 1.0"
            
            # Window type classification should be valid
            window_type = recognizer.get_window_type(problem_text)
            assert isinstance(window_type, WindowType), "window_type should be WindowType enum"
            
            # Category classification should be valid
            category = recognizer.classify_problem_category(problem_text)
            assert isinstance(category, ProblemCategory), "category should be ProblemCategory enum"
            
            # Difficulty estimation should be valid
            difficulty = recognizer.estimate_difficulty(problem_text)
            assert isinstance(difficulty, Difficulty), "difficulty should be Difficulty enum"
            
            # Full classification should work
            classification = recognizer.suggest_approach(problem_text)
            assert isinstance(classification.keywords, list), "keywords should be a list"
            assert isinstance(classification.time_complexity, str), "time_complexity should be string"
            assert isinstance(classification.space_complexity, str), "space_complexity should be string"
            assert isinstance(classification.related_patterns, list), "related_patterns should be list"
            assert isinstance(classification.implementation_hints, list), "implementation_hints should be list"
            
        except Exception as e:
            pytest.fail(f"Pattern recognition failed for input '{problem_text[:50]}...': {e}")
    
    def test_end_to_end_workflow_property(self):
        """
        Feature: sliding-window-pattern, Property: End-to-end workflow
        
        Property: A user should be able to go from problem description to
        working solution using the provided tools and templates.
        
        This validates the complete workflow integration.
        """
        # Simulate user workflow
        problem_description = "Find the maximum sum of any contiguous subarray of size 3"
        
        # Step 1: Analyze the problem
        recognizer = PatternRecognizer()
        classification = recognizer.suggest_approach(problem_description)
        
        assert classification.window_type == WindowType.FIXED, "Should identify as fixed window"
        assert classification.confidence_score > 0.5, "Should have reasonable confidence"
        
        # Step 2: Use the suggested approach
        arr = [1, 2, 3, 4, 5, 6]
        k = 3
        
        # Should be able to solve using core template
        result = fixed_window_template(arr, k, sum)
        assert result == 15, "Should find maximum sum correctly"  # [4, 5, 6] = 15
        
        # Step 3: Verify with example problem
        solver = MaximumSumSubarray()
        example_result = solver.solve(arr, k)
        assert example_result == result, "Example solver should match template result"
        
        # Step 4: Get educational information
        problem_info = solver.get_problem_info()
        assert 'time_complexity' in problem_info, "Should provide complexity information"
        assert 'learning_objectives' in problem_info, "Should provide learning objectives"


if __name__ == "__main__":
    # Run the tests
    pytest.main([__file__, "-v"])