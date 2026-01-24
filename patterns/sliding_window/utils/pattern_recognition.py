"""
Pattern Recognition System for Sliding Window Problems

This module provides intelligent pattern recognition to help identify when
sliding window techniques should be used and which specific approach is most
appropriate for a given problem.

The PatternRecognizer analyzes problem descriptions, identifies key indicators,
and provides guidance on implementation approach and template selection.
"""

import re
from dataclasses import dataclass
from typing import Dict, List, Optional, Set, Tuple
from enum import Enum


class WindowType(Enum):
    """Types of sliding window patterns."""
    FIXED = "fixed"
    VARIABLE = "variable"
    UNKNOWN = "unknown"


class ProblemCategory(Enum):
    """Categories of sliding window problems."""
    MAXIMUM_SUM = "maximum_sum"
    MINIMUM_SUM = "minimum_sum"
    MAXIMUM_LENGTH = "maximum_length"
    MINIMUM_LENGTH = "minimum_length"
    SUBSTRING_MATCHING = "substring_matching"
    FREQUENCY_COUNTING = "frequency_counting"
    DISTINCT_ELEMENTS = "distinct_elements"
    AVERAGE_CALCULATION = "average_calculation"
    ELEMENT_FINDING = "element_finding"
    UNKNOWN = "unknown"


class Difficulty(Enum):
    """Problem difficulty levels."""
    EASY = "easy"
    MEDIUM = "medium"
    HARD = "hard"


@dataclass
class ProblemClassification:
    """
    Classifies sliding window problems for educational and implementation purposes.
    
    This class encapsulates all the information needed to understand a sliding
    window problem and choose the appropriate solution approach.
    """
    window_type: WindowType
    difficulty: Difficulty
    problem_category: ProblemCategory
    keywords: List[str]
    confidence_score: float  # 0.0 to 1.0
    time_complexity: str
    space_complexity: str
    related_patterns: List[str]
    suggested_template: str
    implementation_hints: List[str]


class PatternRecognizer:
    """
    Intelligent pattern recognition system for sliding window problems.
    
    This class analyzes problem descriptions and provides guidance on:
    - Whether sliding window technique is appropriate
    - Which type of sliding window to use (fixed vs variable)
    - Problem difficulty and category classification
    - Template and implementation recommendations
    """
    
    # Keywords that strongly indicate sliding window problems
    SLIDING_WINDOW_INDICATORS = {
        'strong': {
            'subarray', 'substring', 'consecutive', 'contiguous', 'window',
            'sliding', 'k elements', 'fixed size', 'maximum sum', 'minimum sum',
            'longest', 'shortest', 'optimal subarray'
        },
        'moderate': {
            'sequence', 'range', 'interval', 'segment', 'continuous',
            'adjacent', 'neighboring', 'block', 'chunk'
        },
        'weak': {
            'array', 'string', 'list', 'elements', 'characters',
            'maximum', 'minimum', 'optimal', 'best'
        }
    }
    
    # Keywords for fixed vs variable window classification
    FIXED_WINDOW_KEYWORDS = {
        'k consecutive', 'k elements', 'fixed size', 'size k', 'exactly k',
        'k adjacent', 'k contiguous', 'window of size', 'k-length',
        'every k elements', 'groups of k', 'k items', 'consecutive elements',
        'consecutive', 'any k', 'any 4', 'any 3', 'any 5', 'any 6', 'any 7', 'any 8', 'any 9',
        'size 1', 'size 2', 'size 3', 'size 4', 'size 5', 'size 6', 'size 7', 'size 8', 'size 9',
        'of size', 'length k', 'length 1', 'length 2', 'length 3', 'length 4', 'length 5'
    }
    
    VARIABLE_WINDOW_KEYWORDS = {
        'longest', 'shortest', 'maximum length', 'minimum length',
        'at most', 'at least', 'no more than', 'exactly', 'without repeating',
        'distinct', 'unique', 'target sum', 'condition', 'satisfies',
        'contains all', 'covers', 'includes'
    }
    
    # Problem category indicators
    CATEGORY_KEYWORDS = {
        ProblemCategory.MAXIMUM_SUM: {
            'maximum sum', 'max sum', 'largest sum', 'greatest sum',
            'highest sum', 'best sum', 'optimal sum'
        },
        ProblemCategory.MINIMUM_SUM: {
            'minimum sum', 'min sum', 'smallest sum', 'least sum',
            'lowest sum', 'worst sum'
        },
        ProblemCategory.MAXIMUM_LENGTH: {
            'longest', 'maximum length', 'max length', 'largest length',
            'greatest length', 'biggest', 'most elements'
        },
        ProblemCategory.MINIMUM_LENGTH: {
            'shortest', 'minimum length', 'min length', 'smallest length',
            'least length', 'fewest elements', 'minimum window'
        },
        ProblemCategory.SUBSTRING_MATCHING: {
            'substring', 'contains', 'includes', 'covers', 'matches',
            'pattern', 'anagram', 'permutation', 'all characters'
        },
        ProblemCategory.FREQUENCY_COUNTING: {
            'frequency', 'count', 'occurrences', 'appears', 'times',
            'character count', 'element count', 'histogram'
        },
        ProblemCategory.DISTINCT_ELEMENTS: {
            'distinct', 'unique', 'different', 'no repeating', 'no duplicates',
            'without repetition', 'all different', 'variety'
        },
        ProblemCategory.AVERAGE_CALCULATION: {
            'average', 'mean', 'avg', 'arithmetic mean'
        },
        ProblemCategory.ELEMENT_FINDING: {
            'find element', 'locate', 'search', 'maximum element',
            'minimum element', 'largest element', 'smallest element'
        }
    }
    
    # Difficulty indicators
    DIFFICULTY_INDICATORS = {
        Difficulty.EASY: {
            'fixed size', 'k consecutive', 'simple sum', 'basic',
            'straightforward', 'direct'
        },
        Difficulty.MEDIUM: {
            'at most', 'at least', 'condition', 'frequency', 'distinct',
            'without repeating', 'target', 'constraint'
        },
        Difficulty.HARD: {
            'minimum window', 'covers all', 'multiple conditions',
            'complex constraint', 'optimization', 'advanced',
            'all characters', 'permutation', 'anagram'
        }
    }
    
    @classmethod
    def is_sliding_window_problem(cls, problem_description: str) -> Tuple[bool, float]:
        """
        Analyze problem description to determine if sliding window is appropriate.
        
        Args:
            problem_description: Text description of the problem
            
        Returns:
            Tuple of (is_sliding_window, confidence_score)
            confidence_score ranges from 0.0 to 1.0
        """
        if not problem_description:
            return False, 0.0
        
        text = problem_description.lower()
        
        # Calculate confidence based on keyword presence
        strong_matches = sum(1 for keyword in cls.SLIDING_WINDOW_INDICATORS['strong'] 
                           if keyword in text)
        moderate_matches = sum(1 for keyword in cls.SLIDING_WINDOW_INDICATORS['moderate'] 
                             if keyword in text)
        weak_matches = sum(1 for keyword in cls.SLIDING_WINDOW_INDICATORS['weak'] 
                         if keyword in text)
        
        # Weight the matches
        confidence = (strong_matches * 0.4 + moderate_matches * 0.3 + weak_matches * 0.1)
        confidence = min(confidence, 1.0)  # Cap at 1.0
        
        # Additional pattern matching for common problem structures
        pattern_matches = [
            r'maximum.*sum.*k.*consecutive',
            r'longest.*substring.*without.*repeating',
            r'minimum.*window.*contains.*all',
            r'k.*elements.*maximum',
            r'subarray.*size.*k',
            r'sliding.*window',
            r'fixed.*size.*\d+',
            r'at most.*k.*distinct'
        ]
        
        for pattern in pattern_matches:
            if re.search(pattern, text):
                confidence += 0.2
        
        confidence = min(confidence, 1.0)
        is_sliding_window = confidence >= 0.3
        
        return is_sliding_window, confidence
    
    @classmethod
    def get_window_type(cls, problem_description: str) -> WindowType:
        """
        Determine if problem needs fixed or variable window size.
        
        Args:
            problem_description: Text description of the problem
            
        Returns:
            WindowType enum indicating fixed, variable, or unknown
        """
        if not problem_description:
            return WindowType.UNKNOWN
        
        text = problem_description.lower()
        
        fixed_score = sum(1 for keyword in cls.FIXED_WINDOW_KEYWORDS 
                         if keyword in text)
        variable_score = sum(1 for keyword in cls.VARIABLE_WINDOW_KEYWORDS 
                           if keyword in text)
        
        # Look for specific patterns
        if re.search(r'k\s+(consecutive|elements|adjacent)', text):
            fixed_score += 2
        if re.search(r'size\s+k', text):
            fixed_score += 2
        if re.search(r'size\s+\d+', text):  # Match "size 3", "size 4", etc.
            fixed_score += 3
        if re.search(r'of\s+size\s+\d+', text):  # Match "of size 3", etc.
            fixed_score += 3
        if re.search(r'exactly\s+\d+', text):
            fixed_score += 1
        if re.search(r'any\s+\d+\s+(consecutive|elements)', text):
            fixed_score += 3
        if re.search(r'\d+\s+consecutive', text):
            fixed_score += 3
            
        if re.search(r'longest|shortest', text):
            variable_score += 2
        if re.search(r'at\s+(most|least)', text):
            variable_score += 2
        if re.search(r'without\s+repeating', text):
            variable_score += 2
        
        if fixed_score > variable_score:
            return WindowType.FIXED
        elif variable_score > fixed_score:
            return WindowType.VARIABLE
        else:
            return WindowType.UNKNOWN
    
    @classmethod
    def classify_problem_category(cls, problem_description: str) -> ProblemCategory:
        """
        Classify the problem into a specific category.
        
        Args:
            problem_description: Text description of the problem
            
        Returns:
            ProblemCategory enum
        """
        if not problem_description:
            return ProblemCategory.UNKNOWN
        
        text = problem_description.lower()
        
        # Score each category
        category_scores = {}
        for category, keywords in cls.CATEGORY_KEYWORDS.items():
            score = sum(1 for keyword in keywords if keyword in text)
            if score > 0:
                category_scores[category] = score
        
        if not category_scores:
            return ProblemCategory.UNKNOWN
        
        # Return category with highest score
        return max(category_scores.items(), key=lambda x: x[1])[0]
    
    @classmethod
    def estimate_difficulty(cls, problem_description: str) -> Difficulty:
        """
        Estimate problem difficulty based on keywords and complexity indicators.
        
        Args:
            problem_description: Text description of the problem
            
        Returns:
            Difficulty enum
        """
        if not problem_description:
            return Difficulty.EASY
        
        text = problem_description.lower()
        
        # Score each difficulty level
        difficulty_scores = {}
        for difficulty, keywords in cls.DIFFICULTY_INDICATORS.items():
            score = sum(1 for keyword in keywords if keyword in text)
            if score > 0:
                difficulty_scores[difficulty] = score
        
        # Additional complexity indicators
        complexity_indicators = [
            ('multiple conditions', Difficulty.HARD, 2),
            ('minimum window', Difficulty.HARD, 2),
            ('all characters', Difficulty.HARD, 1),
            ('at most.*distinct', Difficulty.MEDIUM, 1),
            ('without repeating', Difficulty.MEDIUM, 1),
            ('frequency', Difficulty.MEDIUM, 1),
            ('k consecutive', Difficulty.EASY, 1),
            ('fixed size', Difficulty.EASY, 1)
        ]
        
        for pattern, difficulty, weight in complexity_indicators:
            if re.search(pattern, text):
                difficulty_scores[difficulty] = difficulty_scores.get(difficulty, 0) + weight
        
        if not difficulty_scores:
            return Difficulty.EASY
        
        # Return difficulty with highest score
        return max(difficulty_scores.items(), key=lambda x: x[1])[0]
    
    @classmethod
    def suggest_approach(cls, problem_description: str) -> ProblemClassification:
        """
        Provide comprehensive implementation guidance for identified problems.
        
        Args:
            problem_description: Text description of the problem
            
        Returns:
            ProblemClassification with detailed guidance
        """
        if not problem_description:
            return ProblemClassification(
                window_type=WindowType.UNKNOWN,
                difficulty=Difficulty.EASY,
                problem_category=ProblemCategory.UNKNOWN,
                keywords=[],
                confidence_score=0.0,
                time_complexity="Unknown",
                space_complexity="Unknown",
                related_patterns=[],
                suggested_template="None",
                implementation_hints=[]
            )
        
        # Analyze the problem
        is_sw, confidence = cls.is_sliding_window_problem(problem_description)
        window_type = cls.get_window_type(problem_description)
        category = cls.classify_problem_category(problem_description)
        difficulty = cls.estimate_difficulty(problem_description)
        
        # Extract keywords
        text = problem_description.lower()
        keywords = []
        for keyword_set in cls.SLIDING_WINDOW_INDICATORS.values():
            keywords.extend([kw for kw in keyword_set if kw in text])
        
        # Determine complexities and suggestions based on analysis
        time_complexity = "O(n)" if is_sw else "Unknown"
        space_complexity = cls._get_space_complexity(category, window_type)
        suggested_template = cls._get_suggested_template(window_type, category)
        related_patterns = cls._get_related_patterns(category)
        implementation_hints = cls._get_implementation_hints(window_type, category, difficulty)
        
        return ProblemClassification(
            window_type=window_type,
            difficulty=difficulty,
            problem_category=category,
            keywords=list(set(keywords)),  # Remove duplicates
            confidence_score=confidence,
            time_complexity=time_complexity,
            space_complexity=space_complexity,
            related_patterns=related_patterns,
            suggested_template=suggested_template,
            implementation_hints=implementation_hints
        )
    
    @classmethod
    def _get_space_complexity(cls, category: ProblemCategory, window_type: WindowType) -> str:
        """Determine space complexity based on problem characteristics."""
        if category in [ProblemCategory.FREQUENCY_COUNTING, ProblemCategory.DISTINCT_ELEMENTS]:
            return "O(k) to O(n)"
        elif category in [ProblemCategory.SUBSTRING_MATCHING]:
            return "O(m) where m is pattern length"
        elif window_type == WindowType.FIXED and category in [
            ProblemCategory.MAXIMUM_SUM, ProblemCategory.MINIMUM_SUM, ProblemCategory.AVERAGE_CALCULATION
        ]:
            return "O(1)"
        else:
            return "O(k) where k is window size"
    
    @classmethod
    def _get_suggested_template(cls, window_type: WindowType, category: ProblemCategory) -> str:
        """Suggest the most appropriate template."""
        if window_type == WindowType.FIXED:
            if category in [ProblemCategory.MAXIMUM_SUM, ProblemCategory.MINIMUM_SUM, 
                          ProblemCategory.AVERAGE_CALCULATION]:
                return "fixed_window_template_optimized_sum"
            else:
                return "fixed_window_template_advanced"
        elif window_type == WindowType.VARIABLE:
            if category in [ProblemCategory.FREQUENCY_COUNTING, ProblemCategory.DISTINCT_ELEMENTS]:
                return "variable_window_template_with_frequency"
            elif category == ProblemCategory.SUBSTRING_MATCHING:
                return "variable_window_template_advanced"
            else:
                return "variable_window_template_basic"
        else:
            return "Analyze problem further to determine appropriate template"
    
    @classmethod
    def _get_related_patterns(cls, category: ProblemCategory) -> List[str]:
        """Get related algorithmic patterns."""
        pattern_map = {
            ProblemCategory.MAXIMUM_SUM: ["Two Pointers", "Prefix Sum", "Kadane's Algorithm"],
            ProblemCategory.MINIMUM_SUM: ["Two Pointers", "Prefix Sum"],
            ProblemCategory.MAXIMUM_LENGTH: ["Two Pointers", "Hash Map"],
            ProblemCategory.MINIMUM_LENGTH: ["Two Pointers", "Hash Map"],
            ProblemCategory.SUBSTRING_MATCHING: ["Hash Map", "Two Pointers", "String Matching"],
            ProblemCategory.FREQUENCY_COUNTING: ["Hash Map", "Counting Sort"],
            ProblemCategory.DISTINCT_ELEMENTS: ["Hash Set", "Two Pointers"],
            ProblemCategory.AVERAGE_CALCULATION: ["Prefix Sum", "Mathematical Optimization"],
            ProblemCategory.ELEMENT_FINDING: ["Two Pointers", "Binary Search"]
        }
        return pattern_map.get(category, ["Two Pointers"])
    
    @classmethod
    def _get_implementation_hints(cls, window_type: WindowType, category: ProblemCategory, 
                                difficulty: Difficulty) -> List[str]:
        """Provide specific implementation hints."""
        hints = []
        
        # Window type specific hints
        if window_type == WindowType.FIXED:
            hints.extend([
                "Use incremental calculation: add new element, subtract old element",
                "Initialize with first window, then slide one position at a time",
                "Consider optimizing for sum operations with O(1) space"
            ])
        elif window_type == WindowType.VARIABLE:
            hints.extend([
                "Use two pointers: left and right boundaries",
                "Expand window when beneficial, contract when constraint violated",
                "Track window state (sum, frequency, etc.) during expansion/contraction"
            ])
        
        # Category specific hints
        if category == ProblemCategory.FREQUENCY_COUNTING:
            hints.append("Use hash map to track character/element frequencies")
        elif category == ProblemCategory.DISTINCT_ELEMENTS:
            hints.append("Use hash set or frequency map to track distinct elements")
        elif category in [ProblemCategory.MAXIMUM_SUM, ProblemCategory.MINIMUM_SUM]:
            hints.append("Consider using incremental sum calculation for efficiency")
        
        # Difficulty specific hints
        if difficulty == Difficulty.HARD:
            hints.extend([
                "Consider multiple conditions and complex state tracking",
                "May require nested loops or additional data structures",
                "Test with edge cases and complex constraints"
            ])
        elif difficulty == Difficulty.MEDIUM:
            hints.append("Balance between expansion and contraction conditions carefully")
        
        return hints


# Convenience functions for quick analysis
def analyze_problem(problem_description: str) -> ProblemClassification:
    """
    Quick analysis function for problem classification.
    
    Args:
        problem_description: Text description of the problem
        
    Returns:
        Complete problem classification with implementation guidance
    """
    return PatternRecognizer.suggest_approach(problem_description)


def is_sliding_window(problem_description: str) -> bool:
    """
    Quick check if a problem is suitable for sliding window technique.
    
    Args:
        problem_description: Text description of the problem
        
    Returns:
        True if sliding window is recommended, False otherwise
    """
    is_sw, confidence = PatternRecognizer.is_sliding_window_problem(problem_description)
    return is_sw and confidence >= 0.5


def get_template_recommendation(problem_description: str) -> str:
    """
    Get template recommendation for a problem.
    
    Args:
        problem_description: Text description of the problem
        
    Returns:
        Name of recommended template function
    """
    classification = analyze_problem(problem_description)
    return classification.suggested_template