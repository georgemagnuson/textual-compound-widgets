#!/usr/bin/env python3
"""
labeled_phone.py
================
Generated: 2025-10-02
Purpose: LabeledPhone widget with integrated phone number validation

This module provides a phone number input widget that extends LabeledInput with
built-in phone validation using the validate_phone module.

KEY FEATURES:
- US and international phone format validation
- Digit extraction and formatting
- Auto-sanitization on get_value()
- Visual validation feedback (red/green borders)
- Consistent embedded label design

USAGE:
    from components import LabeledPhone

    # Simple phone field
    phone = LabeledPhone(
        label="Phone Number",
        placeholder="(555) 123-4567",
        id="phone"
    )

    # Required phone field
    phone = LabeledPhone(
        label="Contact Number",
        placeholder="Enter phone number",
        required=True,
        id="contact-phone"
    )
"""

from .labeled_input import LabeledInput
from .validation import validate_phone


class LabeledPhone(LabeledInput):
    """
    A phone number input widget with integrated validation.

    This widget extends LabeledInput to provide automatic phone validation
    using the validate_phone module. It validates US and international formats.
    """

    def __init__(
        self,
        label: str = "Phone Number",
        placeholder: str = "(555) 123-4567",
        value: str = "",
        required: bool = True,
        name: str | None = None,
        id: str | None = None,
        classes: str | None = None,
        disabled: bool = False,
    ):
        """
        Initialize the LabeledPhone widget.

        Args:
            label: The label text to display in border title
            placeholder: Placeholder text for the phone field
            value: Initial phone value
            required: Whether this field is required (default: True)
            name: Name of the widget
            id: ID of the widget
            classes: CSS classes to apply
            disabled: Whether the widget is disabled
        """
        super().__init__(
            label=label,
            placeholder=placeholder,
            value=value,
            password=False,
            type="text",
            max_length=20,  # Reasonable phone length with formatting
            name=name,
            id=id,
            classes=classes,
            disabled=disabled,
        )

        self.set_required(required)
        self.set_custom_validator(validate_phone)

    def get_digits_only(self) -> str:
        """
        Extract only the digits from the phone number.

        Returns:
            String containing only digits (e.g., "5551234567")
        """
        phone_value = self.value.strip()
        return "".join(c for c in phone_value if c.isdigit())

    def format_us_phone(self) -> str:
        """
        Format the phone number as US format (555) 123-4567.

        Returns:
            Formatted phone number, or original if not 10 digits.
        """
        digits = self.get_digits_only()

        if len(digits) == 10:
            return f"({digits[:3]}) {digits[3:6]}-{digits[6:]}"
        elif len(digits) == 11 and digits[0] == "1":
            return f"+1 ({digits[1:4]}) {digits[4:7]}-{digits[7:]}"
        else:
            return self.value.strip()
