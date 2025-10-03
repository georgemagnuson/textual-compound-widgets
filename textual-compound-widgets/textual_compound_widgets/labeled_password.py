#!/usr/bin/env python3
"""
labeled_password.py
===================
Generated: 2025-10-02
Purpose: LabeledPassword widget with show/hide toggle and strength validation

This module provides a password input widget that extends LabeledInput with
built-in password strength validation and a show/hide toggle button.

KEY FEATURES:
- Password masking with show/hide toggle
- Password strength validation
- Strength indicator in border subtitle
- Auto-sanitization on get_value()
- Visual validation feedback (red/green borders)
- Consistent embedded label design

LAYOUT:
  ┌─ Password ─────────────────┐
  │  ●●●●●●●●    [Show] [Hide] │
  └─ Strength: Medium ──────────┘

USAGE:
    from components import LabeledPassword

    # Simple password field
    password = LabeledPassword(
        label="Password",
        placeholder="Enter password",
        id="password"
    )

    # Required password with minimum strength
    password = LabeledPassword(
        label="Create Password",
        placeholder="Minimum 8 characters",
        required=True,
        min_strength=3,  # Require "good" strength
        id="new-password"
    )

    # Get validated, sanitized value
    clean_password = password.get_value()  # Auto-sanitized by default
"""

from textual.containers import Container, Horizontal
from textual.widgets import Input, Button, Static
from textual.reactive import reactive
from textual import on
from .validation import validate_password


class LabeledPassword(Container):
    """
    A password input widget with show/hide toggle and strength validation.

    This widget provides password masking, toggling visibility, and strength validation
    using the validate_password module.
    """

    # Reactive attributes
    label = reactive("")
    value = reactive("")
    is_masked = reactive(True)
    required = reactive(True)

    def __init__(
        self,
        label: str = "Password",
        placeholder: str = "Enter password",
        value: str = "",
        required: bool = True,
        min_strength: int = 2,  # Minimum strength: 0=weak, 1=fair, 2=good, 3=strong, 4=very strong
        name: str | None = None,
        id: str | None = None,
        classes: str | None = None,
        disabled: bool = False,
    ):
        """
        Initialize the LabeledPassword widget.

        Args:
            label: The label text to display in border title
            placeholder: Placeholder text for the password field
            value: Initial password value
            required: Whether this field is required (default: True)
            min_strength: Minimum password strength (0-4, default: 2)
            name: Name of the widget
            id: ID of the widget
            classes: CSS classes to apply
            disabled: Whether the widget is disabled
        """
        super().__init__(
            name=name,
            id=id,
            classes=classes,
            disabled=disabled,
        )

        self.label = label
        self.value = value
        self.required = required
        self.min_strength = min_strength
        self.placeholder = placeholder
        self._has_been_focused = False

        # Set border title
        if label:
            border_label = f"{label} *" if required else label
            self.border_title = border_label

    def compose(self):
        """Create the password input and toggle button."""
        with Horizontal(classes="password-container"):
            yield Input(
                placeholder=self.placeholder,
                value=self.value,
                password=True,
                id="password-input",
                classes="password-field"
            )
            yield Button("Show", id="toggle-btn", classes="password-toggle")

    def watch_label(self, new_label: str) -> None:
        """Update the border title when label changes."""
        border_label = f"{new_label} *" if self.required and new_label else new_label
        self.border_title = border_label if border_label else ""

    @on(Input.Changed, "#password-input")
    def _on_password_changed(self, event: Input.Changed) -> None:
        """Handle password input changes."""
        event.stop()
        self.value = event.value

        # Validate password strength if has content
        if self.value.strip():
            self._validate_password()

    @on(Input.Submitted, "#password-input")
    def _on_password_submitted(self, event: Input.Submitted) -> None:
        """Handle password submission (Enter key)."""
        event.stop()
        self._validate_password()

    @on(Button.Pressed, "#toggle-btn")
    def _on_toggle_pressed(self, event: Button.Pressed) -> None:
        """Toggle password visibility."""
        event.stop()
        password_input = self.query_one("#password-input", Input)
        toggle_btn = self.query_one("#toggle-btn", Button)

        self.is_masked = not self.is_masked
        password_input.password = self.is_masked

        if self.is_masked:
            toggle_btn.label = "Show"
        else:
            toggle_btn.label = "Hide"

    def _validate_password(self) -> bool:
        """
        Validate password strength.

        Returns:
            True if password meets minimum strength requirements.
        """
        password_value = self.value.strip()

        # Check if required and empty
        if not password_value:
            if self.required:
                self.border_subtitle = "Password is required"
                self.remove_class("-valid")
                self.add_class("-invalid")
                return False
            else:
                self.border_subtitle = ""
                self.remove_class("-valid", "-invalid")
                return True

        # Validate password strength
        is_valid, message = validate_password(password_value)

        # Extract strength from message (e.g., "Password strength: Good")
        strength_score = self._calculate_strength_score(password_value)

        if strength_score >= self.min_strength:
            self.border_subtitle = message
            self.remove_class("-invalid")
            self.add_class("-valid")
            return True
        else:
            self.border_subtitle = f"{message} (Minimum: {self._strength_name(self.min_strength)})"
            self.remove_class("-valid")
            self.add_class("-invalid")
            return False

    def _calculate_strength_score(self, password: str) -> int:
        """
        Calculate password strength score (0-4).

        Returns:
            0=Very Weak, 1=Weak, 2=Fair, 3=Good, 4=Strong
        """
        score = 0

        # Length
        if len(password) >= 8:
            score += 1
        if len(password) >= 12:
            score += 1

        # Character variety
        has_lower = any(c.islower() for c in password)
        has_upper = any(c.isupper() for c in password)
        has_digit = any(c.isdigit() for c in password)
        has_special = any(not c.isalnum() for c in password)

        if has_lower and has_upper:
            score += 1
        if has_digit:
            score += 1
        if has_special:
            score += 1

        # Cap at 4
        return min(score, 4)

    def _strength_name(self, score: int) -> str:
        """Convert strength score to name."""
        names = ["Very Weak", "Weak", "Fair", "Good", "Strong"]
        return names[min(score, 4)]

    def get_value(self, sanitized: bool = True) -> str:
        """
        Get the password value with optional automatic sanitization.

        Args:
            sanitized: If True (default), sanitize the value to remove dangerous characters.
                      If False, return the raw value.

        Returns:
            The password value, sanitized by default for security.
        """
        try:
            password_input = self.query_one("#password-input", Input)
            raw_value = password_input.value
        except:
            raw_value = self.value

        if sanitized:
            from .sanitizer import sanitize_for_input_widget
            return sanitize_for_input_widget(raw_value)
        return raw_value

    def set_value(self, value: str) -> None:
        """Set the password value."""
        self.value = value
        try:
            password_input = self.query_one("#password-input", Input)
            password_input.value = value
        except:
            pass

    def validate_content(self) -> bool:
        """
        Validate the password.

        Returns:
            True if password meets requirements.
        """
        return self._validate_password()

    def set_required(self, required: bool = True) -> None:
        """Mark password as required."""
        self.required = required
        if self.label:
            border_label = f"{self.label} *" if required else self.label
            self.border_title = border_label

    def clear_validation(self) -> None:
        """Clear all validation styling."""
        self.border_subtitle = ""
        self.remove_class("-valid", "-invalid")

    def focus(self, scroll_visible: bool = True) -> None:
        """Focus the password input field."""
        try:
            password_input = self.query_one("#password-input", Input)
            password_input.focus(scroll_visible)
        except:
            pass
