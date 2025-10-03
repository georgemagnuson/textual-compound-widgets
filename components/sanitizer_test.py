#!/usr/bin/env python3
"""
sanitizer_test.py
=================
Generated: 2025-10-02
Purpose: Test suite for sanitizer utilities

Run with: python components/sanitizer_test.py
"""

from sanitizer import (
    sanitize_input,
    sanitize_display,
    remove_ansi_escapes,
    remove_control_characters,
    remove_non_printable,
    validate_safe_string,
)


def test_ansi_escapes():
    """Test ANSI escape sequence removal."""
    print("Testing ANSI escape removal...")

    tests = [
        ("\x1b[31mRed Text\x1b[0m", "Red Text"),
        ("Normal\x1b[1;32mGreen\x1b[0mText", "NormalGreenText"),
        ("\x1b[2J\x1b[HClear Screen", "Clear Screen"),
        ("No escapes here", "No escapes here"),
    ]

    for input_text, expected in tests:
        result = remove_ansi_escapes(input_text)
        status = "✓" if result == expected else "✗"
        print(f"  {status} {repr(input_text)[:40]} -> {repr(result)}")
        if result != expected:
            print(f"    Expected: {repr(expected)}")


def test_control_characters():
    """Test control character removal."""
    print("\nTesting control character removal...")

    tests = [
        ("Hello\x00World", "HelloWorld", False),
        ("Line1\nLine2", "Line1Line2", False),
        ("Line1\nLine2", "Line1\nLine2", True),  # allow newlines
        ("Tab\there", "Tabhere", False),
        ("Bell\x07Test", "BellTest", False),
    ]

    for input_text, expected, allow_nl in tests:
        result = remove_control_characters(input_text, allow_newline=allow_nl)
        status = "✓" if result == expected else "✗"
        print(f"  {status} {repr(input_text)} (nl={allow_nl}) -> {repr(result)}")


def test_non_printable():
    """Test non-printable character removal."""
    print("\nTesting non-printable removal...")

    tests = [
        ("Hello\u200bWorld", "HelloWorld"),  # Zero-width space
        ("Test\u200eRTL", "TestRTL"),  # Left-to-right mark
        ("Normal Text", "Normal Text"),
    ]

    for input_text, expected in tests:
        result = remove_non_printable(input_text)
        status = "✓" if result == expected else "✗"
        print(f"  {status} {repr(input_text)} -> {repr(result)}")


def test_sanitize_input():
    """Test strict input sanitization."""
    print("\nTesting strict input sanitization...")

    tests = [
        ("Hello\nWorld", "HelloWorld"),  # Removes newlines
        ("\x1b[31mRed\x1b[0m", "Red"),  # Removes ANSI
        ("Good Text", "Good Text"),  # Preserves good text
        ("Test\x00\x01\x02", "Test"),  # Removes null and control chars
    ]

    for input_text, expected in tests:
        result = sanitize_input(input_text)
        status = "✓" if result == expected else "✗"
        print(f"  {status} {repr(input_text)} -> {repr(result)}")


def test_sanitize_display():
    """Test moderate display sanitization."""
    print("\nTesting display sanitization...")

    tests = [
        ("Hello\nWorld", "Hello\nWorld", True),  # Keeps newlines when allowed
        ("Hello\nWorld", "HelloWorld", False),  # Removes when not allowed
        ("\x1b[31mRed\x1b[0m", "Red", False),  # Always removes ANSI
        ("Good\x00Bad", "GoodBad", False),  # Removes null bytes
    ]

    for input_text, expected, allow_nl in tests:
        result = sanitize_display(input_text, allow_newlines=allow_nl)
        status = "✓" if result == expected else "✗"
        print(f"  {status} {repr(input_text)} (nl={allow_nl}) -> {repr(result)}")


def test_validate_safe():
    """Test safe string validation."""
    print("\nTesting safe string validation...")

    tests = [
        ("Safe text", True, False),
        ("Safe\ntext", False, False),  # newline not allowed
        ("Safe\ntext", True, True),  # newline allowed
        ("\x1b[31mBad", False, False),  # ANSI escape
        ("Control\x00Char", False, False),  # null byte
    ]

    for input_text, expected, allow_nl in tests:
        result = validate_safe_string(input_text, allow_newlines=allow_nl)
        status = "✓" if result == expected else "✗"
        print(f"  {status} {repr(input_text)} (nl={allow_nl}) -> {result}")


def test_max_length():
    """Test max length enforcement."""
    print("\nTesting max length enforcement...")

    result = sanitize_input("This is a very long string", max_length=10)
    expected = "This is a "
    status = "✓" if result == expected else "✗"
    print(f"  {status} Length 26 -> max 10: {repr(result)}")


def test_injection_attacks():
    """Test against common injection patterns."""
    print("\nTesting injection attack patterns...")

    # Common malicious patterns
    attacks = [
        "\x1b[2J\x1b[HClear screen attack",
        "Bell spam\x07\x07\x07\x07",
        "Cursor move\x1b[10;10H",
        "Style injection\x1b[1;31m",
        "Null byte\x00injection",
        "Unicode tricks\u202e\u202d",
    ]

    for attack in attacks:
        result = sanitize_input(attack)
        # Check that dangerous characters are removed
        is_safe = validate_safe_string(result)
        status = "✓" if is_safe else "✗"
        print(f"  {status} {repr(attack)[:40]}")
        print(f"     -> {repr(result)[:40]}")


if __name__ == "__main__":
    print("=" * 60)
    print("SANITIZER TEST SUITE")
    print("=" * 60)

    test_ansi_escapes()
    test_control_characters()
    test_non_printable()
    test_sanitize_input()
    test_sanitize_display()
    test_validate_safe()
    test_max_length()
    test_injection_attacks()

    print("\n" + "=" * 60)
    print("TEST SUITE COMPLETE")
    print("=" * 60)
