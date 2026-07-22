"""
validate_date.py
================
Generated: 2025-09-25.1328
Purpose: Date validation functions

This module provides comprehensive date validation including:
- Format validation (multiple formats supported)
- Range checking (min/max dates)
- Leap year validation
- Business date validation
- Relative date validation

Supported Formats:
- YYYY-MM-DD (ISO format)
- MM/DD/YYYY (US format)
- DD/MM/YYYY (International format)
- DD-MM-YYYY (European format)
- Month DD, YYYY (Written format)
"""

import re
from datetime import datetime, date, timedelta
from typing import Tuple, Optional, List, Union


def validate_date(date_input: str, date_format: str = "auto") -> Tuple[bool, str]:
    """
    Validate date input with flexible format support.
    
    Args:
        date_input: Date string to validate
        date_format: Expected format ("auto", "iso", "us", "eu", "written")
        
    Returns:
        Tuple of (is_valid, error_message)
        
    Examples:
        >>> validate_date("2025-01-15")
        (True, "")
        
        >>> validate_date("02/30/2025")
        (False, "Invalid date: February 30th doesn't exist")
    """
    if not date_input or not date_input.strip():
        return False, "Date is required"
    
    date_input = date_input.strip()
    
    try:
        parsed_date = parse_date(date_input, date_format)
        if not parsed_date:
            return False, "Invalid date format"
        
        # Validate the date is reasonable (not too far in past/future)
        is_valid, error = validate_date_range(parsed_date)
        if not is_valid:
            return False, error
        
        return True, ""
        
    except ValueError as e:
        return False, f"Invalid date: {str(e)}"
    except Exception:
        return False, "Invalid date format"


def parse_date(date_input: str, date_format: str = "auto") -> Optional[date]:
    """
    Parse date string into date object with format detection.
    
    Args:
        date_input: Date string to parse
        date_format: Format hint ("auto", "iso", "us", "eu", "written")
        
    Returns:
        Parsed date object or None if parsing fails
    """
    date_input = date_input.strip()
    
    # Define format patterns in priority order
    formats = []
    
    if date_format == "auto":
        formats = [
            "%Y-%m-%d",      # ISO: 2025-01-15
            "%m/%d/%Y",      # US: 01/15/2025
            "%d/%m/%Y",      # International: 15/01/2025
            "%d-%m-%Y",      # European: 15-01-2025
            "%B %d, %Y",     # Written: January 15, 2025
            "%b %d, %Y",     # Short written: Jan 15, 2025
            "%d %B %Y",      # International written: 15 January 2025
            "%d %b %Y",      # Short international: 15 Jan 2025
        ]
    elif date_format == "iso":
        formats = ["%Y-%m-%d"]
    elif date_format == "us":
        formats = ["%m/%d/%Y", "%m-%d-%Y"]
    elif date_format == "eu":
        formats = ["%d/%m/%Y", "%d-%m-%Y"]
    elif date_format == "written":
        formats = ["%B %d, %Y", "%b %d, %Y", "%d %B %Y", "%d %b %Y"]
    
    for fmt in formats:
        try:
            dt = datetime.strptime(date_input, fmt)
            return dt.date()
        except ValueError:
            continue
    
    return None


def validate_date_range(input_date: date, 
                       min_date: Optional[date] = None,
                       max_date: Optional[date] = None) -> Tuple[bool, str]:
    """
    Validate date is within acceptable range.
    
    Args:
        input_date: Date to validate
        min_date: Minimum allowed date (default: 1900-01-01)
        max_date: Maximum allowed date (default: 2100-12-31)
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    # Set reasonable defaults
    if min_date is None:
        min_date = date(1900, 1, 1)
    if max_date is None:
        max_date = date(2100, 12, 31)
    
    if input_date < min_date:
        return False, f"Date too far in the past (minimum: {min_date.strftime('%Y-%m-%d')})"
    
    if input_date > max_date:
        return False, f"Date too far in the future (maximum: {max_date.strftime('%Y-%m-%d')})"
    
    return True, ""


def validate_birth_date(date_input: str) -> Tuple[bool, str]:
    """
    Validate birth date (must be in past, reasonable age range).
    
    Args:
        date_input: Birth date string to validate
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    is_valid, error = validate_date(date_input)
    if not is_valid:
        return is_valid, error
    
    parsed_date = parse_date(date_input)
    if not parsed_date:
        return False, "Invalid date format"
    
    today = date.today()
    
    # Must be in the past
    if parsed_date >= today:
        return False, "Birth date must be in the past"
    
    # Reasonable age limits (0-150 years)
    max_age_date = today - timedelta(days=150 * 365.25)
    
    if parsed_date < max_age_date:
        return False, "Birth date too far in the past (maximum age: 150 years)"
    
    return True, ""


def validate_future_date(date_input: str, min_days_ahead: int = 1) -> Tuple[bool, str]:
    """
    Validate date is in the future (for events, appointments, etc.).
    
    Args:
        date_input: Date string to validate
        min_days_ahead: Minimum days in the future (default: 1)
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    is_valid, error = validate_date(date_input)
    if not is_valid:
        return is_valid, error
    
    parsed_date = parse_date(date_input)
    if not parsed_date:
        return False, "Invalid date format"
    
    today = date.today()
    min_date = today + timedelta(days=min_days_ahead)
    
    if parsed_date < min_date:
        if min_days_ahead == 0:
            return False, "Date cannot be in the past"
        elif min_days_ahead == 1:
            return False, "Date must be at least tomorrow"
        else:
            return False, f"Date must be at least {min_days_ahead} days in the future"
    
    return True, ""


def validate_business_date(date_input: str) -> Tuple[bool, str]:
    """
    Validate business date (Monday-Friday, not holidays).
    
    Args:
        date_input: Date string to validate
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    is_valid, error = validate_date(date_input)
    if not is_valid:
        return is_valid, error
    
    parsed_date = parse_date(date_input)
    if not parsed_date:
        return False, "Invalid date format"
    
    # Check if weekday (Monday=0, Sunday=6)
    if parsed_date.weekday() >= 5:  # Saturday=5, Sunday=6
        return False, "Date must be a business day (Monday-Friday)"
    
    # Note: Holiday checking would require additional holiday data
    # For now, just check weekdays
    
    return True, ""


def validate_date_after(date_input: str, after_date: Union[str, date]) -> Tuple[bool, str]:
    """
    Validate date is after another date.
    
    Args:
        date_input: Date string to validate
        after_date: Date that input must be after (string or date object)
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    is_valid, error = validate_date(date_input)
    if not is_valid:
        return is_valid, error
    
    parsed_date = parse_date(date_input)
    if not parsed_date:
        return False, "Invalid date format"
    
    # Parse after_date if it's a string
    if isinstance(after_date, str):
        after_date_obj = parse_date(after_date)
        if not after_date_obj:
            return False, "Invalid comparison date format"
    else:
        after_date_obj = after_date
    
    if parsed_date <= after_date_obj:
        return False, f"Date must be after {after_date_obj.strftime('%Y-%m-%d')}"
    
    return True, ""


def format_date(input_date: Union[str, date], output_format: str = "iso") -> str:
    """
    Format date for display.
    
    Args:
        input_date: Date to format (string or date object)
        output_format: Output format ("iso", "us", "eu", "written")
        
    Returns:
        Formatted date string or original string if parsing fails
    """
    if isinstance(input_date, str):
        parsed = parse_date(input_date)
        if not parsed:
            return input_date
    else:
        parsed = input_date
    
    formats = {
        "iso": "%Y-%m-%d",
        "us": "%m/%d/%Y", 
        "eu": "%d/%m/%Y",
        "written": "%B %d, %Y"
    }
    
    fmt = formats.get(output_format, "%Y-%m-%d")
    return parsed.strftime(fmt)


def get_date_formats() -> List[str]:
    """
    Get list of supported date formats with examples.
    
    Returns:
        List of format descriptions
    """
    return [
        "YYYY-MM-DD (2025-01-15)",
        "MM/DD/YYYY (01/15/2025)",
        "DD/MM/YYYY (15/01/2025)",
        "DD-MM-YYYY (15-01-2025)",
        "Month DD, YYYY (January 15, 2025)",
        "DD Month YYYY (15 January 2025)",
    ]


def is_leap_year(year: int) -> bool:
    """
    Check if year is a leap year.
    
    Args:
        year: Year to check
        
    Returns:
        True if leap year, False otherwise
    """
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


def calculate_age(birth_date_input: str) -> Optional[int]:
    """
    Calculate age from birth date.
    
    Args:
        birth_date_input: Birth date string
        
    Returns:
        Age in years or None if invalid date
    """
    parsed_date = parse_date(birth_date_input)
    if not parsed_date:
        return None
    
    today = date.today()
    age = today.year - parsed_date.year

    # Adjust if birthday hasn't occurred this year. Compare (month, day)
    # tuples directly rather than constructing date(today.year, ...), which
    # raises ValueError for a Feb 29 birth date in a non-leap current year.
    if (today.month, today.day) < (parsed_date.month, parsed_date.day):
        age -= 1

    return age
