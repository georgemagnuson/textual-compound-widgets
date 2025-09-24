"""
validate_password.py
====================
Generated: 2025-09-24.1420
Purpose: Password validation functions

This module provides password validation including:
- Length requirements
- Character complexity
- Common password checking
- Strength scoring

Validation Rules:
- Configurable minimum length
- Upper/lowercase requirements
- Number and special character requirements
- No common passwords
"""

import re
from typing import Tuple, List


def validate_password(password: str, min_length: int = 8) -> Tuple[bool, str]:
    """
    Validate password strength.
    
    Args:
        password: Password to validate
        min_length: Minimum password length (default: 8)
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    if not password:
        return False, "Password is required"
    
    # Length check
    if len(password) < min_length:
        return False, f"Password must be at least {min_length} characters"
    
    # Check for at least one uppercase letter
    if not re.search(r'[A-Z]', password):
        return False, "Password must contain at least one uppercase letter"
    
    # Check for at least one lowercase letter
    if not re.search(r'[a-z]', password):
        return False, "Password must contain at least one lowercase letter"
    
    # Check for at least one digit
    if not re.search(r'\d', password):
        return False, "Password must contain at least one number"
    
    # Check for at least one special character
    if not re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
        return False, "Password must contain at least one special character"
    
    # Check against common passwords
    if is_common_password(password):
        return False, "Password is too common - please choose a stronger password"
    
    return True, ""


def validate_password_simple(password: str, min_length: int = 6) -> Tuple[bool, str]:
    """
    Simple password validation (length only).
    
    Args:
        password: Password to validate
        min_length: Minimum password length (default: 6)
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    if not password:
        return False, "Password is required"
    
    if len(password) < min_length:
        return False, f"Password must be at least {min_length} characters"
    
    return True, ""


def password_strength_score(password: str) -> int:
    """
    Calculate password strength score (0-100).
    
    Args:
        password: Password to score
        
    Returns:
        Strength score from 0 (weakest) to 100 (strongest)
    """
    if not password:
        return 0
    
    score = 0
    
    # Length bonus
    score += min(len(password) * 4, 50)
    
    # Character variety bonuses
    if re.search(r'[a-z]', password):
        score += 5
    if re.search(r'[A-Z]', password):
        score += 5
    if re.search(r'\d', password):
        score += 5
    if re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
        score += 10
    
    # Deductions
    if is_common_password(password):
        score -= 20
    
    # Repeated characters penalty
    if has_repeated_chars(password):
        score -= 10
    
    return max(0, min(100, score))


def get_password_requirements() -> List[str]:
    """
    Get list of password requirements.
    
    Returns:
        List of password requirement strings
    """
    return [
        "At least 8 characters long",
        "Contains uppercase letter (A-Z)",
        "Contains lowercase letter (a-z)", 
        "Contains number (0-9)",
        "Contains special character (!@#$%^&*)",
        "Not a common password"
    ]


def is_common_password(password: str) -> bool:
    """
    Check if password is in common passwords list.
    
    Args:
        password: Password to check
        
    Returns:
        True if password is common, False otherwise
    """
    # Common passwords list (partial - would be much longer in production)
    common_passwords = {
        "password", "123456", "password123", "admin", "qwerty",
        "letmein", "welcome", "monkey", "dragon", "master",
        "shadow", "12345678", "abc123", "iloveyou", "princess",
        "welcome123", "password1", "123456789", "qwerty123"
    }
    
    return password.lower() in common_passwords


def has_repeated_chars(password: str, max_repeat: int = 2) -> bool:
    """
    Check if password has too many repeated characters.
    
    Args:
        password: Password to check
        max_repeat: Maximum allowed consecutive repeats
        
    Returns:
        True if password has excessive repeats
    """
    count = 1
    for i in range(1, len(password)):
        if password[i] == password[i-1]:
            count += 1
            if count > max_repeat:
                return True
        else:
            count = 1
    return False


def validate_password_match(password: str, confirm_password: str) -> Tuple[bool, str]:
    """
    Validate that passwords match.
    
    Args:
        password: Original password
        confirm_password: Confirmation password
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    if not confirm_password:
        return False, "Password confirmation is required"
    
    if password != confirm_password:
        return False, "Passwords do not match"
    
    return True, ""
