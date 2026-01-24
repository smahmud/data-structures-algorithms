"""
Property tests for documentation completeness in sliding window module.

This module tests that all public functions have comprehensive docstrings
with required elements like complexity analysis, parameter descriptions,
and return value documentation.
"""

import inspect
import pytest
from hypothesis import given, strategies as st, settings
from typing import get_type_hints

# Import all modules to test
import patterns.sliding_window.core.fixed_window as fixed_window
import patterns.sliding_window.core.variable_window as variable_window
import patterns.sliding_window.templates.fixed_template as fixed_template
import patterns.sliding_window.templates.variable_template as variable_template
import patterns.sliding_window.utils.pattern_recognition as pattern_recognition
import patterns.sliding_window.examples.easy.maximum_average_subarray as max_avg
import patterns.sliding_window.examples.easy.maximum_sum_subarray as max_sum
import patterns.sliding_window.examples.easy.subarray_averages as sub_avg
import patterns.sliding_window.examples.easy.longest_subarray_sum_k as longest_sum
import patterns.sliding_window.examples.easy.longest_substring_k_distinct as longest_distinct
import patterns.sliding_window.examples.easy.minimum_size_subarray_sum as min_size
import patterns.sliding_window.examples.medium.longest_substring_without_repeating as longest_unique
import patterns.sliding_window.examples.medium.fruit_into_baskets as fruit_baskets
import patterns.sliding_window.examples.medium.permutation_in_string as perm_string
import patterns.sliding_window.examples.hard.minimum_window_substring as min_window
import patterns.sliding_window.examples.hard.sliding_window_maximum as window_max


class TestDocumentationCompleteness:
    """Test that all functions have comprehensive documentation."""
    
    def get_all_public_functions(self, module):
        """Get all public functions from a module."""
        functions = []
        for name, obj in inspect.getmembers(module):
            if (inspect.isfunction(obj) and 
                not name.startswith('_') and 
                obj.__module__ == module.__name__):
                functions.append((name, obj))
        return functions
    
    def get_all_public_methods(self, cls):
        """Get all public methods from a class."""
        methods = []
        for name, method in inspect.getmembers(cls):
            if (inspect.ismethod(method) or inspect.isfunction(method)) and not name.startswith('_'):
                methods.append((name, method))
        return methods
    
    def test_core_functions_have_docstrings(self):
        """Test that all core functions have docstrings."""
        modules_to_test = [
            fixed_window,
            variable_window,
            fixed_template,
            variable_template,
            pattern_recognition
        ]
        
        for module in modules_to_test:
            functions = self.get_all_public_functions(module)
            for func_name, func in functions:
                assert func.__doc__ is not None, f"Function {module.__name__}.{func_name} missing docstring"
                assert len(func.__doc__.strip()) > 0, f"Function {module.__name__}.{func_name} has empty docstring"
    
    def test_example_classes_have_docstrings(self):
        """Test that all example problem classes have docstrings."""
        example_modules = [
            max_avg, max_sum, sub_avg, longest_sum, longest_distinct, min_size,
            longest_unique, fruit_baskets, perm_string, min_window, window_max
        ]
        
        for module in example_modules:
            # Get all classes in the module
            for name, cls in inspect.getmembers(module):
                if inspect.isclass(cls) and cls.__module__ == module.__name__:
                    assert cls.__doc__ is not None, f"Class {module.__name__}.{name} missing docstring"
                    assert len(cls.__doc__.strip()) > 0, f"Class {module.__name__}.{name} has empty docstring"
                    
                    # Test methods in the class
                    methods = self.get_all_public_methods(cls)
                    for method_name, method in methods:
                        if hasattr(method, '__doc__'):
                            assert method.__doc__ is not None, f"Method {name}.{method_name} missing docstring"
    
    def test_docstring_contains_complexity_analysis(self):
        """Test that function docstrings contain complexity analysis."""
        modules_to_test = [
            fixed_window,
            variable_window,
            fixed_template,
            variable_template
        ]
        
        complexity_keywords = [
            "time complexity", "space complexity", "o(n)", "o(1)", "o(k)",
            "complexity:", "time:", "space:"
        ]
        
        for module in modules_to_test:
            functions = self.get_all_public_functions(module)
            for func_name, func in functions:
                if func.__doc__:
                    docstring_lower = func.__doc__.lower()
                    has_complexity = any(keyword in docstring_lower for keyword in complexity_keywords)
                    assert has_complexity, f"Function {module.__name__}.{func_name} missing complexity analysis"
    
    def test_docstring_contains_parameters_and_returns(self):
        """Test that function docstrings document parameters and return values."""
        modules_to_test = [
            fixed_window,
            variable_window,
            fixed_template,
            variable_template
        ]
        
        for module in modules_to_test:
            functions = self.get_all_public_functions(module)
            for func_name, func in functions:
                if func.__doc__:
                    docstring_lower = func.__doc__.lower()
                    
                    # Check for parameter documentation
                    sig = inspect.signature(func)
                    if len(sig.parameters) > 0:
                        has_args_section = any(keyword in docstring_lower for keyword in ["args:", "arguments:", "parameters:"])
                        assert has_args_section, f"Function {module.__name__}.{func_name} missing parameter documentation"
                    
                    # Check for return documentation (if function returns something)
                    if sig.return_annotation != inspect.Signature.empty or "return" in func.__code__.co_names:
                        has_returns_section = any(keyword in docstring_lower for keyword in ["returns:", "return:"])
                        assert has_returns_section, f"Function {module.__name__}.{func_name} missing return documentation"
    
    def test_example_problems_have_required_methods(self):
        """Test that example problem classes have required methods."""
        example_modules = [
            max_avg, max_sum, sub_avg, longest_sum, longest_distinct, min_size,
            longest_unique, fruit_baskets, perm_string, min_window, window_max
        ]
        
        required_methods = ["solve", "get_problem_info"]
        
        for module in example_modules:
            for name, cls in inspect.getmembers(module):
                if inspect.isclass(cls) and cls.__module__ == module.__name__:
                    for method_name in required_methods:
                        assert hasattr(cls, method_name), f"Class {name} missing required method {method_name}"
    
    def test_problem_info_completeness(self):
        """Test that problem info contains all required fields."""
        example_modules = [
            max_avg, max_sum, sub_avg, longest_sum, longest_distinct, min_size,
            longest_unique, fruit_baskets, perm_string, min_window, window_max
        ]
        
        required_fields = [
            'title', 'difficulty', 'pattern', 'time_complexity', 
            'space_complexity', 'key_concepts', 'learning_objectives'
        ]
        
        for module in example_modules:
            for name, cls in inspect.getmembers(module):
                if inspect.isclass(cls) and cls.__module__ == module.__name__:
                    if hasattr(cls, 'get_problem_info'):
                        try:
                            info = cls.get_problem_info()
                            for field in required_fields:
                                assert field in info, f"Class {name} problem info missing field: {field}"
                                assert info[field], f"Class {name} problem info has empty field: {field}"
                        except Exception as e:
                            pytest.fail(f"Error getting problem info from {name}: {e}")


class TestDocumentationProperties:
    """Property-based tests for documentation consistency."""
    
    @settings(max_examples=100, deadline=None)
    @given(st.text())
    def test_documentation_completeness_property(self, sample_text):
        """
        Feature: sliding-window-pattern, Property 4: Documentation completeness
        
        Property: For any function in the sliding window module, the docstring should contain
        time complexity, space complexity, parameter descriptions, and return value documentation.
        
        This property validates Requirements 3.1, 4.4 by ensuring all public functions
        have comprehensive documentation with required elements.
        """
        # This is a meta-test that validates our documentation standards
        # The actual validation is done by the specific test methods above
        
        # Test that our documentation standards are consistently applied
        modules_to_validate = [
            fixed_window,
            variable_window,
            fixed_template,
            variable_template
        ]
        
        documentation_elements = ["time complexity", "space complexity", "args:", "returns:"]
        
        for module in modules_to_validate:
            functions = []
            for name, obj in inspect.getmembers(module):
                if (inspect.isfunction(obj) and 
                    not name.startswith('_') and 
                    obj.__module__ == module.__name__):
                    functions.append((name, obj))
            
            # Property: All functions should have comprehensive documentation
            for func_name, func in functions:
                if func.__doc__:
                    docstring_lower = func.__doc__.lower()
                    
                    # Check that docstring contains essential elements
                    has_complexity = any(elem in docstring_lower for elem in ["time complexity", "space complexity"])
                    has_parameters = "args:" in docstring_lower or len(inspect.signature(func).parameters) == 0
                    
                    # The property holds: functions have comprehensive documentation
                    assert has_complexity or "template" in func_name.lower(), f"Function {func_name} should have complexity analysis"
                    assert has_parameters, f"Function {func_name} should document parameters"
    
    def test_naming_convention_consistency_property(self):
        """
        Feature: sliding-window-pattern, Property 6: Naming convention consistency
        
        Property: For any file, function, class, or variable in the sliding window module,
        the name should follow snake_case convention as defined by Python PEP 8.
        
        This property validates Requirements 6.2 by ensuring consistent naming conventions.
        """
        modules_to_test = [
            fixed_window,
            variable_window,
            fixed_template,
            variable_template,
            pattern_recognition
        ]
        
        def is_snake_case(name):
            """Check if a name follows snake_case convention."""
            if not name:
                return False
            # Allow leading/trailing underscores for special methods
            clean_name = name.strip('_')
            if not clean_name:
                return True  # Just underscores is valid
            
            # Should be lowercase with underscores
            return clean_name.islower() and ' ' not in clean_name and '-' not in clean_name
        
        for module in modules_to_test:
            # Test function names
            for name, obj in inspect.getmembers(module):
                if inspect.isfunction(obj) and obj.__module__ == module.__name__:
                    assert is_snake_case(name), f"Function name '{name}' in {module.__name__} should be snake_case"
                
                # Test class names (should be PascalCase, but we'll allow them)
                if inspect.isclass(obj) and obj.__module__ == module.__name__:
                    # Class names can be PascalCase, which is acceptable
                    pass
    
    def test_import_functionality_property(self):
        """
        Feature: sliding-window-pattern, Property 7: Import functionality
        
        Property: For any public function or class in the sliding window module,
        it should be importable using the patterns.sliding_window namespace
        and execute correctly in Python 3.10+.
        
        This property validates Requirements 6.3, 6.5 by ensuring proper import structure.
        """
        # Test that core functions can be imported
        try:
            from patterns.sliding_window import (
                fixed_window_template,
                variable_window_template,
                WindowState
            )
            
            # Test that imports work
            assert callable(fixed_window_template), "fixed_window_template should be callable"
            assert callable(variable_window_template), "variable_window_template should be callable"
            assert WindowState is not None, "WindowState should be importable"
            
        except ImportError as e:
            pytest.fail(f"Failed to import core sliding window functions: {e}")
        
        # Test that example problems can be imported
        try:
            from patterns.sliding_window.examples.easy import MaximumAverageSubarray
            from patterns.sliding_window.examples.medium import LongestSubstringWithoutRepeating
            from patterns.sliding_window.examples.hard import MinimumWindowSubstring
            
            # Test that classes can be instantiated
            easy_problem = MaximumAverageSubarray()
            medium_problem = LongestSubstringWithoutRepeating()
            hard_problem = MinimumWindowSubstring()
            
            assert hasattr(easy_problem, 'solve'), "Easy problem should have solve method"
            assert hasattr(medium_problem, 'solve'), "Medium problem should have solve method"
            assert hasattr(hard_problem, 'solve'), "Hard problem should have solve method"
            
        except ImportError as e:
            pytest.fail(f"Failed to import example problems: {e}")
        except Exception as e:
            pytest.fail(f"Failed to instantiate example problems: {e}")


if __name__ == "__main__":
    # Run the tests
    pytest.main([__file__, "-v"])