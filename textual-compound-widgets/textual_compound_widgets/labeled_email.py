#!/usr/bin/env python3
"""
labeled_email.py
================
Generated: 2025-10-02
Purpose: LabeledEmail widget with integrated email validation

This module provides an email input widget that extends LabeledInput with
built-in email validation using the validate_email module.

KEY FEATURES:
- Email format validation (RFC 5322 compliant)
- Domain validation
- Length validation (5-254 characters)
- Auto-sanitization on get_value()
- Visual validation feedback (red/green borders)
- Consistent embedded label design

USAGE:
    from components import LabeledEmail

    # Simple email field
    email = LabeledEmail(
        label="Email Address",
        placeholder="user@example.com",
        id="email"
    )

    # Required email field
    email = LabeledEmail(
        label="Email",
        placeholder="Enter your email",
        required=True,
        id="user-email"
    )

    # Get validated, sanitized value
    clean_email = email.get_value()  # Auto-sanitized by default
"""

from .labeled_input import LabeledInput
from .validation import validate_email


class LabeledEmail(LabeledInput):
    """
    An email input widget with integrated validation.

    This widget extends LabeledInput to provide automatic email validation
    using the validate_email module. It validates email format, domain, and length.
    """

    def __init__(
        self,
        label: str = "Email",
        placeholder: str = "user@example.com",
        value: str = "",
        required: bool = True,
        name: str | None = None,
        id: str | None = None,
        classes: str | None = None,
        disabled: bool = False,
    ):
        """
        Initialize the LabeledEmail widget.

        Args:
            label: The label text to display in border title
            placeholder: Placeholder text for the email field
            value: Initial email value
            required: Whether this field is required (default: True)
            name: Name of the widget
            id: ID of the widget
            classes: CSS classes to apply
            disabled: Whether the widget is disabled
        """
        # Initialize parent LabeledInput with email-specific settings
        super().__init__(
            label=label,
            placeholder=placeholder,
            value=value,
            password=False,
            type="text",
            max_length=254,  # RFC 5321 maximum email length
            name=name,
            id=id,
            classes=classes,
            disabled=disabled,
        )

        # Set required state
        self.set_required(required)

        # Set custom validator to use email validation
        self.set_custom_validator(validate_email)

    def validate_email_format(self) -> tuple[bool, str]:
        """
        Validate the email address format.

        Returns:
            Tuple of (is_valid, error_message)
        """
        email_value = self.value.strip()

        if not email_value:
            if self._is_required:
                return False, "Email is required"
            else:
                return True, ""

        return validate_email(email_value)

    def get_domain(self) -> str:
        """
        Extract the domain part of the email address.

        Returns:
            The domain (e.g., "example.com"), or empty string if invalid.
        """
        email_value = self.value.strip()
        if "@" in email_value:
            return email_value.split("@")[1]
        return ""

    def get_local_part(self) -> str:
        """
        Extract the local part of the email address (before @).

        Returns:
            The local part (e.g., "user"), or empty string if invalid.
        """
        email_value = self.value.strip()
        if "@" in email_value:
            return email_value.split("@")[0]
        return ""
