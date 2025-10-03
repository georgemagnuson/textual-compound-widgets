#!/usr/bin/env python3
"""
labeled_checkbox.py
===================
Generated: 2025-10-02
Purpose: LabeledCheckBox widget with embedded label design

This module provides a checkbox widget with an integrated border title label,
consistent with the compound widget library's design philosophy.

KEY FEATURES:
- Checkbox with embedded label in border title
- Consistent styling with other labeled widgets
- Auto-sanitization support for checkbox labels
- Reactive value tracking
- Validation support for required checkboxes

LAYOUT:
  ┌─ Accept Terms & Conditions ─┐
  │     [✓] Checkbox             │
  └──────────────────────────────┘

USAGE:
    from components import LabeledCheckBox

    # Simple checkbox
    checkbox = LabeledCheckBox(
        label="Accept Terms",
        value=False,
        id="terms"
    )

    # Required checkbox
    checkbox = LabeledCheckBox(
        label="I agree to the terms",
        value=False,
        required=True,
        id="terms-checkbox"
    )
"""

from textual.widgets import Checkbox
from textual.containers import Container
from textual.reactive import reactive
from textual import on
from textual.message import Message


class LabeledCheckBox(Container):
    """
    A checkbox widget with integrated border title label.

    This widget provides a Checkbox with embedded label styling
    that matches the visual design of other form fields.
    """

    # Reactive attributes
    label = reactive("")
    value = reactive(False)
    required = reactive(False)

    def __init__(
        self,
        label: str = "",
        value: bool = False,
        required: bool = False,
        name: str | None = None,
        id: str | None = None,
        classes: str | None = None,
        disabled: bool = False,
    ):
        """
        Initialize the LabeledCheckBox widget.

        Args:
            label: The label text to display in border title
            value: Initial checkbox state (True=checked, False=unchecked)
            required: Whether this checkbox must be checked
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

        # Set border title to create embedded label effect
        if label:
            border_label = f"{label} *" if required else label
            self.border_title = border_label

    def compose(self):
        """Create the checkbox component."""
        # Create checkbox without label since label is in border title
        yield Checkbox(
            value=self.value,
            id="checkbox",
            disabled=self.disabled,
            classes="centered-checkbox"
        )

    def on_mount(self) -> None:
        """Set up checkbox after mounting."""
        checkbox = self.query_one("#checkbox", Checkbox)
        checkbox.value = self.value

    def watch_label(self, new_label: str) -> None:
        """Update the border title when label changes."""
        border_label = f"{new_label} *" if self.required and new_label else new_label
        self.border_title = border_label if border_label else ""

    def watch_value(self, new_value: bool) -> None:
        """Update the checkbox state when value changes."""
        try:
            checkbox = self.query_one("#checkbox", Checkbox)
            if checkbox.value != new_value:
                checkbox.value = new_value
        except:
            pass  # Widget not mounted yet

    @on(Checkbox.Changed)
    def _on_checkbox_changed(self, event: Checkbox.Changed) -> None:
        """Handle checkbox state changes."""
        event.stop()  # Prevent bubbling
        self.value = event.value

        # Validate if required
        if self.required:
            if self.value:
                self.remove_class("-invalid")
                self.add_class("-valid")
            else:
                self.remove_class("-valid")
                self.add_class("-invalid")
        else:
            # Non-required checkbox - always valid
            self.remove_class("-invalid")
            if self.value:
                self.add_class("-valid")
            else:
                self.remove_class("-valid")

        # Post change message
        self.post_message(self.Changed(self, self.value))

    class Changed(Message):
        """Posted when the checkbox state changes."""

        def __init__(self, labeled_checkbox: "LabeledCheckBox", value: bool) -> None:
            super().__init__()
            self.labeled_checkbox = labeled_checkbox
            self.value = value

    def get_value(self) -> bool:
        """
        Get the current checkbox state.

        Returns:
            True if checked, False if unchecked.
        """
        try:
            checkbox = self.query_one("#checkbox", Checkbox)
            return checkbox.value
        except:
            return self.value

    def set_value(self, value: bool) -> None:
        """
        Set the checkbox state.

        Args:
            value: True to check, False to uncheck
        """
        self.value = bool(value)

    def toggle(self) -> None:
        """Toggle the checkbox state."""
        self.set_value(not self.get_value())

    def check(self) -> None:
        """Check the checkbox."""
        self.set_value(True)

    def uncheck(self) -> None:
        """Uncheck the checkbox."""
        self.set_value(False)

    def is_checked(self) -> bool:
        """Check if checkbox is checked."""
        return self.get_value()

    def validate_content(self) -> bool:
        """
        Validate the checkbox.

        Returns:
            True if valid (checked if required, or always true if not required).
        """
        if self.required:
            return self.get_value()
        return True  # Non-required checkboxes are always valid

    def set_required(self, required: bool = True) -> None:
        """
        Mark checkbox as required for validation.

        Args:
            required: Whether the checkbox must be checked
        """
        self.required = required
        # Update border label
        if self.label:
            border_label = f"{self.label} *" if required else self.label
            self.border_title = border_label

    def clear_validation(self) -> None:
        """Clear all validation styling."""
        self.remove_class("-valid", "-invalid")

    def focus(self, scroll_visible: bool = True) -> None:
        """Focus this widget by focusing its checkbox."""
        try:
            checkbox = self.query_one("#checkbox", Checkbox)
            checkbox.focus(scroll_visible)
        except:
            pass
