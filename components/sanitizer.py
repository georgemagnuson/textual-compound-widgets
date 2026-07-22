#!/usr/bin/env python3
"""
sanitizer.py
============
Generated: 2025-10-02
Purpose: Shared sanitization utilities for widget content security

This module provides sanitization functions to protect against:
- ANSI escape sequences (terminal manipulation)
- Control characters (except whitelisted safe ones)
- Non-printable characters
- Terminal injection attacks

USAGE:
    from components.sanitizer import sanitize_input, sanitize_display

    # For user input widgets (strict sanitization)
    clean_input = sanitize_input(user_text)

    # For display widgets (allow newlines, basic formatting)
    clean_display = sanitize_display(system_text, allow_newlines=True)

SECURITY PHILOSOPHY:
- Defense in depth: Sanitize at both input and display layers
- Input widgets: Primary defense against malicious user input
- Read-only widgets: Secondary defense against compromised data sources
- Configurable: Different widgets have different safety requirements
"""

import re
import unicodedata


def sanitize_input(text: str, max_length: int | None = None) -> str:
    """
    Strict sanitization for user input widgets.

    Removes all control characters, ANSI escapes, and non-printable characters.
    This is the primary defense for data entering from user keyboard input.

    Args:
        text: The text to sanitize
        max_length: Optional maximum length to enforce

    Returns:
        Sanitized text safe for input widgets

    Example:
        >>> sanitize_input("Hello\\x1b[31mWorld\\x00")
        'HelloWorld'
    """
    if not text:
        return ""

    # Remove ANSI escape sequences
    text = remove_ansi_escapes(text)

    # Remove all control characters (including newlines, tabs, etc.)
    text = remove_control_characters(text, allow_space=True)

    # Remove non-printable characters
    text = remove_non_printable(text)

    # Enforce max length if specified
    if max_length and len(text) > max_length:
        text = text[:max_length]

    return text


def sanitize_display(
    text: str,
    allow_newlines: bool = False,
    allow_tabs: bool = False,
    max_length: int | None = None
) -> str:
    """
    Moderate sanitization for display/read-only widgets.

    Removes dangerous control characters but allows safe formatting characters
    based on widget requirements. This is the secondary defense for data
    from application/database sources.

    Args:
        text: The text to sanitize
        allow_newlines: Whether to allow \\n characters (for multi-line display)
        allow_tabs: Whether to allow \\t characters (for formatting)
        max_length: Optional maximum length to enforce

    Returns:
        Sanitized text safe for display widgets

    Example:
        >>> sanitize_display("Line1\\nLine2\\x1b[31m", allow_newlines=True)
        'Line1\\nLine2'
    """
    if not text:
        return ""

    # Remove ANSI escape sequences
    text = remove_ansi_escapes(text)

    # Remove control characters (but potentially allow some safe ones)
    text = remove_control_characters(
        text,
        allow_newline=allow_newlines,
        allow_tab=allow_tabs,
        allow_space=True
    )

    # Remove non-printable characters
    text = remove_non_printable(text, preserve_newlines=allow_newlines, preserve_tabs=allow_tabs)

    # Enforce max length if specified
    if max_length and len(text) > max_length:
        text = text[:max_length]

    return text


def remove_ansi_escapes(text: str) -> str:
    """
    Remove ANSI escape sequences from text.

    ANSI escapes can manipulate terminal display (colors, cursor position, etc.)
    and should be stripped from user input and untrusted data sources.

    Args:
        text: Text potentially containing ANSI escapes

    Returns:
        Text with ANSI escapes removed

    Example:
        >>> remove_ansi_escapes("\\x1b[31mRed Text\\x1b[0m")
        'Red Text'
    """
    # Match ANSI escape sequences: ESC [ ... m (and other variants)
    # Pattern: \x1b\[ followed by parameters and command letter
    ansi_escape_pattern = re.compile(r'\x1b\[[0-9;]*[A-Za-z]')
    return ansi_escape_pattern.sub('', text)


def remove_control_characters(
    text: str,
    allow_newline: bool = False,
    allow_tab: bool = False,
    allow_space: bool = True
) -> str:
    """
    Remove control characters from text.

    Control characters (ASCII 0-31) can cause unexpected terminal behavior.
    This function removes them while optionally preserving safe ones.

    Args:
        text: Text to process
        allow_newline: Keep \\n (line feed)
        allow_tab: Keep \\t (horizontal tab)
        allow_space: Keep space character (ASCII 32)

    Returns:
        Text with control characters removed

    Example:
        >>> remove_control_characters("Hello\\x00World\\n", allow_newline=True)
        'HelloWorld\\n'
    """
    # Build whitelist of allowed control characters
    allowed = []
    if allow_newline:
        allowed.append('\n')
    if allow_tab:
        allowed.append('\t')
    if allow_space:
        allowed.append(' ')

    # Filter out control characters (ASCII 0-31) except allowed ones
    result = []
    for char in text:
        char_code = ord(char)
        # Keep if: not a control char, or is in allowed list
        if char_code >= 32 or char in allowed:
            result.append(char)

    return ''.join(result)


def remove_non_printable(text: str, preserve_newlines: bool = False, preserve_tabs: bool = False) -> str:
    """
    Remove non-printable Unicode characters.

    This removes characters that have no visual representation, including:
    - Zero-width characters
    - Directional marks
    - Other non-printable Unicode categories

    Args:
        text: Text to process
        preserve_newlines: Keep \\n characters
        preserve_tabs: Keep \\t characters

    Returns:
        Text with non-printable characters removed

    Example:
        >>> remove_non_printable("Hello\\u200bWorld")  # Zero-width space
        'HelloWorld'
    """
    result = []
    for char in text:
        # Preserve newlines/tabs if requested
        if preserve_newlines and char == '\n':
            result.append(char)
            continue
        if preserve_tabs and char == '\t':
            result.append(char)
            continue

        # Keep only printable characters
        # Category check: not Control (Cc), not Format (Cf), not Surrogate (Cs)
        category = unicodedata.category(char)
        if category[0] not in ('C',):  # C = Control categories
            result.append(char)

    return ''.join(result)


def validate_safe_string(text: str, allow_newlines: bool = False) -> bool:
    """
    Check if a string is already safe (contains no dangerous characters).

    Useful for validation without modification - returns True if the text
    doesn't need sanitization.

    Args:
        text: Text to validate
        allow_newlines: Whether newlines are considered safe

    Returns:
        True if text is safe, False if it contains dangerous characters

    Example:
        >>> validate_safe_string("Safe text")
        True
        >>> validate_safe_string("Bad\\x1b[31mtext")
        False
    """
    if not text:
        return True

    # Check for ANSI escapes
    if re.search(r'\x1b\[', text):
        return False

    # Check for dangerous control characters
    for char in text:
        char_code = ord(char)
        # Allow space (32), newline if specified, otherwise reject control chars
        if char_code < 32:
            if char == '\n' and allow_newlines:
                continue
            return False

    return True


# Convenience functions for specific widget types
def sanitize_for_input_widget(text: str, max_length: int | None = None) -> str:
    """
    Sanitize text for LabeledInput widgets.
    Single-line input with strict sanitization.
    """
    return sanitize_input(text, max_length=max_length)


def sanitize_for_textarea_widget(text: str, max_length: int | None = None) -> str:
    """
    Sanitize text for LabeledTextArea widgets.
    Multi-line input with newlines allowed.
    """
    return sanitize_display(text, allow_newlines=True, max_length=max_length)


def sanitize_for_readonly_widget(text: str, max_length: int | None = None) -> str:
    """
    Sanitize text for LabeledReadOnly widgets.
    Single-line display with moderate sanitization.
    """
    return sanitize_display(text, allow_newlines=False, max_length=max_length)


def sanitize_for_readonly_area_widget(text: str, max_length: int | None = None) -> str:
    """
    Sanitize text for LabeledReadOnlyArea widgets.
    Multi-line display with newlines allowed.
    """
    return sanitize_display(text, allow_newlines=True, max_length=max_length)
