"""
validate_email.py
=================
Generated: 2025-09-24.1420
Purpose: Email validation functions

This module provides comprehensive email validation including:
- Basic format checking (@ and . presence)
- Domain validation
- Length limits
- Special character handling

Validation Rules:
- Must contain exactly one @ symbol
- Must have domain with at least one dot
- Length between 5 and 254 characters
- Must start and end with alphanumeric
- No consecutive dots allowed
"""

import re
from typing import Tuple


def validate_email(email: str) -> Tuple[bool, str]:
    """
    Validate email address format.
    
    Args:
        email: Email address to validate
        
    Returns:
        Tuple of (is_valid, error_message)
        - is_valid: True if email is valid, False otherwise
        - error_message: Empty string if valid, error description if invalid
        
    Examples:
        >>> validate_email("user@example.com")
        (True, "")
        
        >>> validate_email("invalid-email")
        (False, "Email must contain @ symbol")
    """
    if not email or not email.strip():
        return False, "Email is required"
    
    email = email.strip()
    
    # Length check
    if len(email) < 5:
        return False, "Email too short (minimum 5 characters)"
    
    if len(email) > 254:
        return False, "Email too long (maximum 254 characters)"
    
    # Must contain exactly one @ symbol
    if email.count('@') != 1:
        return False, "Email must contain exactly one @ symbol"
    
    # Split into local and domain parts
    try:
        local, domain = email.split('@')
    except ValueError:
        return False, "Invalid email format"
    
    # Local part validation
    if not local:
        return False, "Email must have content before @"
    
    if len(local) > 64:
        return False, "Email local part too long"
    
    # Domain part validation  
    if not domain:
        return False, "Email must have domain after @"
    
    if '.' not in domain:
        return False, "Domain must contain at least one dot"
    
    # No consecutive dots
    if '..' in email:
        return False, "Email cannot contain consecutive dots"
    
    # Must not start or end with dot
    if email.startswith('.') or email.endswith('.'):
        return False, "Email cannot start or end with dot"
    
    # Basic regex pattern for additional validation
    email_pattern = re.compile(
        r'^[a-zA-Z0-9._%-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    )
    
    if not email_pattern.match(email):
        return False, "Invalid email format"
    
    return True, ""


def validate_email_simple(email: str) -> Tuple[bool, str]:
    """
    Simple email validation (basic @ and . check).
    
    Less strict validation for cases where full validation is too restrictive.
    
    Args:
        email: Email address to validate
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    if not email or not email.strip():
        return False, "Email is required"
    
    email = email.strip()
    
    if '@' not in email:
        return False, "Email must contain @ symbol"
    
    if '.' not in email:
        return False, "Email must contain domain with ."
    
    if len(email) < 5:
        return False, "Email too short"
    
    return True, ""


def is_valid_email_domain(domain: str) -> bool:
    """
    Check if domain part of email is valid.
    
    Args:
        domain: Domain part to validate (e.g., "example.com")
        
    Returns:
        True if domain is valid format
    """
    if not domain or len(domain) < 3:
        return False
    
    if not re.match(r'^[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$', domain):
        return False
    
    return True
