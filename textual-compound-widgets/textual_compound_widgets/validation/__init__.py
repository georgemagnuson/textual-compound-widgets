"""
validation/__init__.py
======================
Generated: 2025-09-24.1420
Purpose: Validation module initialization

This module provides modular validation functions for form fields.
Each validation type has its own module for easy maintenance and updates.

Available Validators:
- validate_email: Email format validation
- validate_name: Name format and length validation  
- validate_age: Age range and numeric validation
- validate_phone: Phone number format validation
- validate_password: Password strength validation
- validate_url: URL format validation

Usage:
    from validation import validate_email, validate_name, validate_age
    
    # Use individual validators
    is_valid, error_msg = validate_email("user@example.com")
    is_valid, error_msg = validate_name("John Doe")
    is_valid, error_msg = validate_age("25")
"""

from .validate_email import validate_email
from .validate_name import validate_name
from .validate_age import validate_age
from .validate_phone import validate_phone
from .validate_password import validate_password
from .validate_url import validate_url

__all__ = [
    "validate_email",
    "validate_name", 
    "validate_age",
    "validate_phone",
    "validate_password",
    "validate_url"
]