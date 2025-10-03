#!/usr/bin/env python3
"""
labeled_age.py
==============
Generated: 2025-10-02
Purpose: LabeledAge widget with integrated age range validation

This module provides an age input widget that extends LabeledInput with
built-in age validation using the validate_age module.

KEY FEATURES:
- Integer-only input
- Age range validation (13-120 years, COPPA compliant)
- Auto-sanitization on get_value()
- Visual validation feedback (red/green borders)
- Consistent embedded label design

USAGE:
    from components import LabeledAge

    # Simple age field
    age = LabeledAge(
        label="Age",
        placeholder="18",
        id="age"
    )

    # Required age field with custom range
    age = LabeledAge(
        label="Your Age",
        placeholder="Enter your age",
        required=True,
        min_age=18,
        max_age=100,
        id="user-age"
    )
"""

from .labeled_input import LabeledInput
from .validation import validate_age


class LabeledAge(LabeledInput):
    """
    An age input widget with integrated validation.

    This widget extends LabeledInput to provide automatic age validation
    using the validate_age module. It validates age range and integer input.
    """

    def __init__(
        self,
        label: str = "Age",
        placeholder: str = "18",
        value: str = "",
        required: bool = True,
        min_age: int = 13,  # COPPA compliance
        max_age: int = 120,
        name: str | None = None,
        id: str | None = None,
        classes: str | None = None,
        disabled: bool = False,
    ):
        """
        Initialize the LabeledAge widget.

        Args:
            label: The label text to display in border title
            placeholder: Placeholder text for the age field
            value: Initial age value
            required: Whether this field is required (default: True)
            min_age: Minimum valid age (default: 13, COPPA compliance)
            max_age: Maximum valid age (default: 120)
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
            type="integer",  # Integer input type
            max_length=3,  # Max 3 digits for age
            restrict=r"[0-9]*",  # Only allow digits
            name=name,
            id=id,
            classes=classes,
            disabled=disabled,
        )

        self.set_required(required)
        self.min_age = min_age
        self.max_age = max_age

        # Set custom validator
        self.set_custom_validator(lambda age_str: self._validate_age_range(age_str))

    def _validate_age_range(self, age_str: str) -> tuple[bool, str]:
        """
        Validate age with custom range.

        Args:
            age_str: Age as string

        Returns:
            Tuple of (is_valid, error_message)
        """
        # First use standard validation
        is_valid, message = validate_age(age_str)

        if not is_valid:
            return is_valid, message

        # Check custom range
        try:
            age_int = int(age_str)
            if age_int < self.min_age:
                return False, f"Minimum age is {self.min_age}"
            if age_int > self.max_age:
                return False, f"Maximum age is {self.max_age}"
        except ValueError:
            return False, "Must be a number"

        return True, message

    def get_age_int(self) -> int | None:
        """
        Get the age as an integer.

        Returns:
            Age as integer, or None if invalid.
        """
        age_str = self.value.strip()
        try:
            return int(age_str)
        except ValueError:
            return None

    def is_adult(self, adult_age: int = 18) -> bool:
        """
        Check if the age qualifies as adult.

        Args:
            adult_age: Minimum age to be considered adult (default: 18)

        Returns:
            True if age >= adult_age, False otherwise.
        """
        age = self.get_age_int()
        if age is None:
            return False
        return age >= adult_age

    def is_coppa_compliant(self) -> bool:
        """
        Check if age is COPPA compliant (13+).

        Returns:
            True if age >= 13, False otherwise.
        """
        return self.is_adult(adult_age=13)
