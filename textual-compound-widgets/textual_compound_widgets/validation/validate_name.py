"""
validate_name.py
================
Generated: 2025-09-24.1420
Purpose: Name validation functions

This module provides name validation including:
- Length requirements
- Character validation
- Format checking
- Special cases handling

Validation Rules:
- Minimum 2 characters
- Maximum 100 characters  
- Only letters, spaces, hyphens, apostrophes
- Must start and end with letter
- No consecutive spaces or special chars
"""

import re
from typing import Tuple


def validate_name(name: str) -> Tuple[bool, str]:
    """
    Validate person's name.
    
    Args:
        name: Name to validate
        
    Returns:
        Tuple of (is_valid, error_message)
        
    Examples:
        >>> validate_name("John Doe")
        (True, "")
        
        >>> validate_name("J")
        (False, "Name too short (minimum 2 characters)")
    """
    if not name or not name.strip():
        return False, "Name is required"
    
    name = name.strip()
    
    # Length validation
    if len(name) < 2:
        return False, "Name too short (minimum 2 characters)"
    
    if len(name) > 100:
        return False, "Name too long (maximum 100 characters)"
    
    # Character validation - only letters, spaces, hyphens, apostrophes
    if not re.match(r"^[a-zA-Z\s'-]+$", name):
        return False, "Name can only contain letters, spaces, hyphens, and apostrophes"
    
    # Must start and end with letter
    if not (name[0].isalpha() and name[-1].isalpha()):
        return False, "Name must start and end with a letter"
    
    # No consecutive spaces
    if '  ' in name:
        return False, "Name cannot contain consecutive spaces"
    
    # No consecutive special characters
    if '--' in name or "''" in name or " -" in name or "- " in name:
        return False, "Invalid character sequence in name"
    
    return True, ""


def validate_first_name(name: str) -> Tuple[bool, str]:
    """
    Validate first name (single word).
    
    Args:
        name: First name to validate
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    if not name or not name.strip():
        return False, "First name is required"
    
    name = name.strip()
    
    # First names should typically be single words
    if ' ' in name:
        return False, "First name should be a single word"
    
    # Use general name validation for other rules
    is_valid, error = validate_name(name)
    if not is_valid:
        return False, error.replace("Name", "First name")
    
    return True, ""


def validate_last_name(name: str) -> Tuple[bool, str]:
    """
    Validate last name.
    
    Args:
        name: Last name to validate
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    if not name or not name.strip():
        return False, "Last name is required"
    
    name = name.strip()
    
    # Use general name validation
    is_valid, error = validate_name(name)
    if not is_valid:
        return False, error.replace("Name", "Last name")
    
    return True, ""


def validate_full_name(name: str) -> Tuple[bool, str]:
    """
    Validate full name (requires at least first and last).
    
    Args:
        name: Full name to validate
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    if not name or not name.strip():
        return False, "Full name is required"
    
    name = name.strip()
    
    # Must have at least 2 words (first and last name)
    words = name.split()
    if len(words) < 2:
        return False, "Please enter both first and last name"
    
    # Use general name validation
    is_valid, error = validate_name(name)
    if not is_valid:
        return False, error
    
    return True, ""


def validate_username(username: str) -> Tuple[bool, str]:
    """
    Validate username (alphanumeric, underscores, hyphens).
    
    Args:
        username: Username to validate
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    if not username or not username.strip():
        return False, "Username is required"
    
    username = username.strip()
    
    # Length validation
    if len(username) < 3:
        return False, "Username too short (minimum 3 characters)"
    
    if len(username) > 30:
        return False, "Username too long (maximum 30 characters)"
    
    # Character validation - alphanumeric, underscores, hyphens only
    if not re.match(r"^[a-zA-Z0-9_-]+$", username):
        return False, "Username can only contain letters, numbers, underscores, and hyphens"
    
    # Must start with letter or number
    if not username[0].isalnum():
        return False, "Username must start with a letter or number"
    
    # Cannot end with underscore or hyphen
    if username.endswith('_') or username.endswith('-'):
        return False, "Username cannot end with underscore or hyphen"
    
    # No consecutive special characters
    if '__' in username or '--' in username or '_-' in username or '-_' in username:
        return False, "Username cannot contain consecutive special characters"
    
    return True, ""
