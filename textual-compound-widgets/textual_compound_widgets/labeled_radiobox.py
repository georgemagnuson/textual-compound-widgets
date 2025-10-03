#!/usr/bin/env python3
"""
labeled_radiobox.py
===================
Generated: 2025-10-02
Purpose: LabeledRadioBox widget with embedded label design

This module provides a radio button group widget with an integrated border title label,
consistent with the compound widget library's design philosophy.

KEY FEATURES:
- Radio button group with embedded label in border title
- Consistent styling with other labeled widgets
- Auto-sanitization support for option labels
- Reactive value tracking
- Validation support for required radio groups

LAYOUT:
  ┌─ Select Payment Method ──────┐
  │  ○ Credit Card                │
  │  ● PayPal                     │
  │  ○ Bank Transfer              │
  └───────────────────────────────┘

USAGE:
    from components import LabeledRadioBox

    # Simple radio group
    radio_group = LabeledRadioBox(
        label="Payment Method",
        options=[
            ("credit", "Credit Card"),
            ("paypal", "PayPal"),
            ("bank", "Bank Transfer"),
        ],
        value="paypal",  # Pre-selected
        id="payment"
    )

    # Required radio group
    radio_group = LabeledRadioBox(
        label="Select an option",
        options=[("opt1", "Option 1"), ("opt2", "Option 2")],
        required=True,
        id="required-radio"
    )
"""

from textual.widgets import RadioButton, RadioSet
from textual.containers import Container, Vertical
from textual.reactive import reactive
from textual import on
from textual.message import Message
from typing import List, Tuple, Optional
from .sanitizer import sanitize_for_input_widget


class LabeledRadioBox(Container):
    """
    A radio button group widget with integrated border title label.

    This widget provides a RadioSet with embedded label styling
    that matches the visual design of other form fields.
    """

    # Reactive attributes
    label = reactive("")
    value = reactive("")
    required = reactive(False)

    def __init__(
        self,
        label: str = "",
        options: List[Tuple[str, str]] | None = None,
        value: str = "",
        required: bool = False,
        name: str | None = None,
        id: str | None = None,
        classes: str | None = None,
        disabled: bool = False,
    ):
        """
        Initialize the LabeledRadioBox widget.

        Args:
            label: The label text to display in border title
            options: List of (value, label) tuples for radio buttons
            value: Initial selected value (must match one of the option values)
            required: Whether a selection is required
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
        self.options = options or []

        # Set border title to create embedded label effect
        if label:
            border_label = f"{label} *" if required else label
            self.border_title = border_label

    def compose(self):
        """Create the radio button group."""
        with RadioSet(id="radioset"):
            for option_value, option_label in self.options:
                yield RadioButton(
                    option_label,
                    value=(option_value == self.value),
                    id=f"radio-{option_value}"
                )

    def on_mount(self) -> None:
        """Set up radio group after mounting."""
        if self.value:
            try:
                radioset = self.query_one("#radioset", RadioSet)
                # Find and press the matching radio button
                for option_value, _ in self.options:
                    if option_value == self.value:
                        radio_button = self.query_one(f"#radio-{option_value}", RadioButton)
                        radio_button.value = True
                        break
            except:
                pass

    def watch_label(self, new_label: str) -> None:
        """Update the border title when label changes."""
        border_label = f"{new_label} *" if self.required and new_label else new_label
        self.border_title = border_label if border_label else ""

    @on(RadioSet.Changed)
    def _on_radioset_changed(self, event: RadioSet.Changed) -> None:
        """Handle radio button selection changes."""
        event.stop()  # Prevent bubbling

        # Find which option was selected
        selected_index = event.index
        if 0 <= selected_index < len(self.options):
            option_value, _ = self.options[selected_index]
            self.value = option_value
        else:
            self.value = ""

        # Validate if required
        if self.required:
            if self.value:
                self.remove_class("-invalid")
                self.add_class("-valid")
            else:
                self.remove_class("-valid")
                self.add_class("-invalid")
        else:
            # Non-required radio group
            if self.value:
                self.remove_class("-invalid")
                self.add_class("-valid")
            else:
                self.remove_class("-valid", "-invalid")

        # Post change message
        self.post_message(self.Changed(self, self.value))

    class Changed(Message):
        """Posted when the radio button selection changes."""

        def __init__(self, labeled_radiobox: "LabeledRadioBox", value: str) -> None:
            super().__init__()
            self.labeled_radiobox = labeled_radiobox
            self.value = value

    def get_value(self, sanitized: bool = True) -> str:
        """
        Get the currently selected radio button value with optional automatic sanitization.

        Args:
            sanitized: If True (default), sanitize the value to remove dangerous characters.
                      If False, return the raw value.

        Returns:
            The value of the selected option, sanitized by default, or empty string if none selected.

        Example:
            # Get sanitized value (recommended)
            clean_value = widget.get_value()

            # Get raw value if needed
            raw_value = widget.get_value(sanitized=False)
        """
        raw_value = ""
        try:
            radioset = self.query_one("#radioset", RadioSet)
            pressed_index = radioset.pressed_index
            if pressed_index is not None and 0 <= pressed_index < len(self.options):
                raw_value = self.options[pressed_index][0]
        except:
            raw_value = self.value

        if sanitized:
            return sanitize_for_input_widget(raw_value)

        return raw_value

    def get_label(self) -> str:
        """
        Get the label of the currently selected radio button.

        Returns:
            The label of the selected option, or empty string if none selected.
        """
        current_value = self.get_value()
        for option_value, option_label in self.options:
            if option_value == current_value:
                return option_label
        return ""

    def set_value(self, value: str) -> None:
        """
        Set the selected radio button by value.

        Args:
            value: The value of the option to select
        """
        self.value = value
        # Update the radio set
        try:
            for idx, (option_value, _) in enumerate(self.options):
                if option_value == value:
                    radio_button = self.query_one(f"#radio-{option_value}", RadioButton)
                    radio_button.value = True
                    break
        except:
            pass

    def validate_content(self) -> bool:
        """
        Validate the radio button selection.

        Returns:
            True if valid (has selection if required, or always true if not required).
        """
        if self.required:
            return bool(self.get_value())
        return True  # Non-required radio groups are always valid

    def set_required(self, required: bool = True) -> None:
        """
        Mark radio group as required for validation.

        Args:
            required: Whether a selection is required
        """
        self.required = required
        # Update border label
        if self.label:
            border_label = f"{self.label} *" if required else self.label
            self.border_title = border_label

    def clear_validation(self) -> None:
        """Clear all validation styling."""
        self.remove_class("-valid", "-invalid")

    def clear_selection(self) -> None:
        """Clear the radio button selection (deselect all)."""
        self.value = ""
        try:
            # Uncheck all radio buttons
            for option_value, _ in self.options:
                radio_button = self.query_one(f"#radio-{option_value}", RadioButton)
                radio_button.value = False
        except:
            pass

    def focus(self, scroll_visible: bool = True) -> None:
        """Focus this widget by focusing its radio set."""
        try:
            radioset = self.query_one("#radioset", RadioSet)
            radioset.focus(scroll_visible)
        except:
            pass
