"""
validate_url.py
===============
Generated: 2025-09-24.1420
Purpose: URL validation functions

This module provides URL validation including:
- Protocol validation (http/https)
- Domain validation
- Path validation
- Query parameter handling

Validation Rules:
- Must start with http:// or https://
- Must have valid domain name
- Optional port numbers
- Optional paths and query parameters
"""

import re
from typing import Tuple
from urllib.parse import urlparse


def validate_url(url: str, require_https: bool = False) -> Tuple[bool, str]:
    """
    Validate URL format.
    
    Args:
        url: URL to validate
        require_https: If True, only allow HTTPS URLs
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    if not url or not url.strip():
        return False, "URL is required"
    
    url = url.strip()
    
    try:
        parsed = urlparse(url)
    except Exception:
        return False, "Invalid URL format"
    
    # Must have scheme (protocol)
    if not parsed.scheme:
        return False, "URL must include protocol (http:// or https://)"
    
    # Validate scheme
    if require_https:
        if parsed.scheme != 'https':
            return False, "URL must use HTTPS protocol"
    else:
        if parsed.scheme not in ['http', 'https']:
            return False, "URL must use HTTP or HTTPS protocol"
    
    # Must have network location (domain)
    if not parsed.netloc:
        return False, "URL must include domain name"
    
    # Basic domain validation
    domain = parsed.netloc.split(':')[0]  # Remove port if present
    if not is_valid_domain(domain):
        return False, "Invalid domain name in URL"
    
    return True, ""


def validate_https_url(url: str) -> Tuple[bool, str]:
    """
    Validate HTTPS URL (secure only).
    
    Args:
        url: URL to validate
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    return validate_url(url, require_https=True)


def validate_website_url(url: str) -> Tuple[bool, str]:
    """
    Validate website URL (must be accessible web page).
    
    Args:
        url: Website URL to validate
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    is_valid, error = validate_url(url)
    if not is_valid:
        return is_valid, error
    
    # Additional checks for website URLs
    parsed = urlparse(url)
    
    # Should not have non-standard ports for websites
    if ':' in parsed.netloc:
        try:
            port = int(parsed.netloc.split(':')[1])
            if port not in [80, 443, 8080, 8443]:
                return False, "Website URL contains unusual port number"
        except (ValueError, IndexError):
            return False, "Invalid port in URL"
    
    return True, ""


def is_valid_domain(domain: str) -> bool:
    """
    Check if domain name is valid format.
    
    Args:
        domain: Domain name to validate
        
    Returns:
        True if domain is valid format
    """
    if not domain or len(domain) > 253:
        return False
    
    # Domain regex pattern
    domain_pattern = re.compile(
        r'^(?:[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?\.)*[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?$'
    )
    
    return bool(domain_pattern.match(domain))


def extract_domain(url: str) -> str:
    """
    Extract domain from URL.
    
    Args:
        url: URL to extract domain from
        
    Returns:
        Domain name or empty string if invalid
    """
    try:
        parsed = urlparse(url)
        return parsed.netloc.split(':')[0]  # Remove port if present
    except Exception:
        return ""


def validate_api_url(url: str) -> Tuple[bool, str]:
    """
    Validate API endpoint URL.
    
    Args:
        url: API URL to validate
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    is_valid, error = validate_url(url, require_https=True)
    if not is_valid:
        return is_valid, error
    
    # API URLs should typically have paths
    parsed = urlparse(url)
    if not parsed.path or parsed.path == '/':
        return False, "API URL should include endpoint path"
    
    return True, ""


def validate_image_url(url: str) -> Tuple[bool, str]:
    """
    Validate image URL format.
    
    Args:
        url: Image URL to validate
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    is_valid, error = validate_url(url)
    if not is_valid:
        return is_valid, error
    
    # Check for common image extensions
    image_extensions = ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.webp', '.svg']
    
    parsed = urlparse(url)
    path_lower = parsed.path.lower()
    
    if not any(path_lower.endswith(ext) for ext in image_extensions):
        return False, "URL does not appear to be an image file"
    
    return True, ""


def format_url(url: str) -> str:
    """
    Format URL by adding protocol if missing.
    
    Args:
        url: URL to format
        
    Returns:
        Formatted URL with protocol
    """
    if not url:
        return url
    
    url = url.strip()
    
    # Add https:// if no protocol specified
    if not url.startswith(('http://', 'https://')):
        url = 'https://' + url
    
    return url
