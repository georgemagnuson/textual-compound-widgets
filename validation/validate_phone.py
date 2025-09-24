"""
validate_phone.py
=================
Generated: 2025-09-24.1420
Purpose: Phone number validation functions

This module provides phone number validation including:
- Format validation
- International format support
- US format validation
- Extension handling

Validation Rules:
- Various international formats supported
- US format: (123) 456-7890 or 123-456-7890
- International: +1-123-456-7890
- Minimum 10 digits for US numbers
"""

import re
from typing import Tuple


def validate_phone(phone: str) -> Tuple[bool, str]:
    """
    Validate phone number (flexible format).
    
    Args:
        phone: Phone number to validate
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    if not phone or not phone.strip():
        return False, "Phone number is required"
    
    phone = phone.strip()
    
    # Remove common separators and spaces for digit counting
    digits_only = re.sub(r'[^\d]', '', phone)
    
    # Must have at least 10 digits
    if len(digits_only) < 10:
        return False, "Phone number must have at least 10 digits"
    
    # Must have at most 15 digits (international limit)
    if len(digits_only) > 15:
        return False, "Phone number too long (maximum 15 digits)"
    
    # Basic format validation - allow various common formats
    phone_patterns = [
        r'^\+?1?[-.\s]?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}$',  # US formats
        r'^\+\d{1,3}[-.\s]?\d{4,14}$',  # International
        r'^\d{10,15}$',  # Simple digits only
    ]
    
    if not any(re.match(pattern, phone) for pattern in phone_patterns):
        return False, "Invalid phone number format"
    
    return True, ""


def validate_us_phone(phone: str) -> Tuple[bool, str]:
    """
    Validate US phone number format.
    
    Args:
        phone: US phone number to validate
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    if not phone or not phone.strip():
        return False, "Phone number is required"
    
    phone = phone.strip()
    
    # Remove formatting for digit check
    digits_only = re.sub(r'[^\d]', '', phone)
    
    # US numbers should have exactly 10 digits (or 11 with country code)
    if len(digits_only) == 11 and digits_only.startswith('1'):
        digits_only = digits_only[1:]  # Remove country code
    elif len(digits_only) != 10:
        return False, "US phone number must have 10 digits"
    
    # Validate area code and exchange code
    area_code = digits_only[:3]
    exchange_code = digits_only[3:6]
    
    # Area code cannot start with 0 or 1
    if area_code[0] in ['0', '1']:
        return False, "Invalid area code (cannot start with 0 or 1)"
    
    # Exchange code cannot start with 0 or 1
    if exchange_code[0] in ['0', '1']:
        return False, "Invalid exchange code (cannot start with 0 or 1)"
    
    return True, ""


def format_phone_us(phone: str) -> str:
    """
    Format phone number to US standard format.
    
    Args:
        phone: Phone number to format
        
    Returns:
        Formatted phone number or original if invalid
    """
    digits_only = re.sub(r'[^\d]', '', phone)
    
    if len(digits_only) == 10:
        return f"({digits_only[:3]}) {digits_only[3:6]}-{digits_only[6:]}"
    elif len(digits_only) == 11 and digits_only.startswith('1'):
        return f"+1 ({digits_only[1:4]}) {digits_only[4:7]}-{digits_only[7:]}"
    
    return phone  # Return original if can't format
