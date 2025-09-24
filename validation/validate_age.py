"""
validate_age.py
===============
Generated: 2025-09-24.1420
Purpose: Age validation functions

This module provides age validation including:
- Numeric validation
- Range checking
- Special age categories
- Birth year conversion

Validation Rules:
- Must be numeric
- Range 0-150 years (configurable)
- Handles birth year input
- Special validation for minors
"""

from typing import Tuple
from datetime import datetime


def validate_age(age_input: str, min_age: int = 0, max_age: int = 150) -> Tuple[bool, str]:
    """
    Validate age input.
    
    Args:
        age_input: Age as string to validate
        min_age: Minimum allowed age (default: 0)
        max_age: Maximum allowed age (default: 150)
        
    Returns:
        Tuple of (is_valid, error_message)
        
    Examples:
        >>> validate_age("25")
        (True, "")
        
        >>> validate_age("abc")
        (False, "Age must be a number")
    """
    if not age_input or not age_input.strip():
        return False, "Age is required"
    
    age_input = age_input.strip()
    
    # Check if it's numeric
    try:
        age = int(age_input)
    except ValueError:
        return False, "Age must be a number"
    
    # Range validation
    if age < min_age:
        return False, f"Age must be at least {min_age}"
    
    if age > max_age:
        return False, f"Age cannot exceed {max_age}"
    
    return True, ""


def validate_adult_age(age_input: str, min_adult_age: int = 18) -> Tuple[bool, str]:
    """
    Validate age for adult-only services.
    
    Args:
        age_input: Age as string to validate
        min_adult_age: Minimum adult age (default: 18)
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    is_valid, error = validate_age(age_input)
    if not is_valid:
        return is_valid, error
    
    age = int(age_input.strip())
    
    if age < min_adult_age:
        return False, f"Must be at least {min_adult_age} years old"
    
    return True, ""


def validate_minor_age(age_input: str, max_minor_age: int = 17) -> Tuple[bool, str]:
    """
    Validate age for minor-only services.
    
    Args:
        age_input: Age as string to validate
        max_minor_age: Maximum minor age (default: 17)
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    is_valid, error = validate_age(age_input)
    if not is_valid:
        return is_valid, error
    
    age = int(age_input.strip())
    
    if age > max_minor_age:
        return False, f"Must be {max_minor_age} years old or younger"
    
    return True, ""


def validate_service_age(age_input: str, min_age: int = 13, max_age: int = 120) -> Tuple[bool, str]:
    """
    Validate age for typical online services.
    
    Args:
        age_input: Age as string to validate
        min_age: Minimum service age (default: 13 for COPPA compliance)
        max_age: Maximum reasonable age (default: 120)
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    is_valid, error = validate_age(age_input, min_age, max_age)
    if not is_valid:
        return is_valid, error
    
    return True, ""


def validate_birth_year(year_input: str) -> Tuple[bool, str]:
    """
    Validate birth year and convert to age.
    
    Args:
        year_input: Birth year as string to validate
        
    Returns:
        Tuple of (is_valid, error_message_or_age)
        - If valid: (True, calculated_age_as_string)
        - If invalid: (False, error_message)
    """
    if not year_input or not year_input.strip():
        return False, "Birth year is required"
    
    year_input = year_input.strip()
    
    try:
        birth_year = int(year_input)
    except ValueError:
        return False, "Birth year must be a number"
    
    current_year = datetime.now().year
    
    # Reasonable birth year range
    if birth_year < (current_year - 150):
        return False, "Birth year too far in the past"
    
    if birth_year > current_year:
        return False, "Birth year cannot be in the future"
    
    # Calculate age
    age = current_year - birth_year
    
    return True, str(age)


def age_to_category(age: int) -> str:
    """
    Convert age to category string.
    
    Args:
        age: Age as integer
        
    Returns:
        Age category string
    """
    if age < 13:
        return "child"
    elif age < 18:
        return "teen"
    elif age < 65:
        return "adult"
    else:
        return "senior"


def is_minor(age_input: str) -> bool:
    """
    Check if age represents a minor (under 18).
    
    Args:
        age_input: Age as string
        
    Returns:
        True if age is under 18, False otherwise
    """
    try:
        age = int(age_input.strip())
        return age < 18
    except (ValueError, AttributeError):
        return False
