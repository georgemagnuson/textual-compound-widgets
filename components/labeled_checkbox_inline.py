#!/usr/bin/env python3
"""
labeled_checkbox_inline.py
===========================
Generated: 2025-10-03
Purpose: LabeledCheckBoxInline widget with inline label design

This module provides a checkbox widget with a label positioned beside it,
rather than in the border title.

KEY FEATURES:
- Checkbox with label positioned inline (beside checkbox)
- Untitled border container
- Consistent styling with other labeled widgets
- Auto-sanitization support for checkbox labels
- Reactive value tracking
- Validation support for required checkboxes

LAYOUT:
  ┌──────────────────────────────┐
  │  [✓] Accept Terms & Conditions│
  └──────────────────────────────┘

USAGE:
    from components import LabeledCheckBoxInline

    # Simple inline checkbox
    checkbox = LabeledCheckBoxInline(
        label="Accept Terms",
        value=False,
        id="terms"
    )

    # Required inline checkbox
    checkbox = LabeledCheckBoxInline(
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


class LabeledCheckBoxInline(Container):
    """
    A checkbox widget with inline label beside the checkbox.

    This widget provides a Checkbox with a Label positioned beside it,
    rather than using a border title label.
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
        Initialize the LabeledCheckBoxInline widget.

        Args:
            label: The label text to display beside the checkbox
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

    def compose(self):
        """Create the checkbox with built-in label."""
        label_text = f"{self.label} *" if self.required and self.label else self.label
        yield Checkbox(
            label=label_text,
            value=self.value,
            id="checkbox",
            disabled=self.disabled
        )

    def on_mount(self) -> None:
        """Set up checkbox after mounting."""
        checkbox = self.query_one("#checkbox", Checkbox)
        checkbox.value = self.value

    def watch_label(self, new_label: str) -> None:
        """Update the checkbox label when label changes."""
        try:
            checkbox = self.query_one("#checkbox", Checkbox)
            label_text = f"{new_label} *" if self.required and new_label else new_label
            checkbox.label = label_text
        except:
            pass  # Widget not mounted yet

    def watch_required(self, new_required: bool) -> None:
        """Update the checkbox label when required status changes."""
        try:
            checkbox = self.query_one("#checkbox", Checkbox)
            label_text = f"{self.label} *" if new_required and self.label else self.label
            checkbox.label = label_text
        except:
            pass  # Widget not mounted yet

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

        # Get the checkbox widget to apply classes directly to it
        checkbox = self.query_one("#checkbox", Checkbox)

        # Validate if required
        if self.required:
            if self.value:
                checkbox.remove_class("-invalid")
                checkbox.add_class("-valid")
            else:
                checkbox.remove_class("-valid")
                checkbox.add_class("-invalid")
        else:
            # Non-required checkbox - always valid
            checkbox.remove_class("-invalid")
            if self.value:
                checkbox.add_class("-valid")
            else:
                checkbox.remove_class("-valid")

        # Post change message
        self.post_message(self.Changed(self, self.value))

    class Changed(Message):
        """Posted when the checkbox state changes."""

        def __init__(self, labeled_checkbox: "LabeledCheckBoxInline", value: bool) -> None:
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

    def clear_validation(self) -> None:
        """Clear all validation styling."""
        try:
            checkbox = self.query_one("#checkbox", Checkbox)
            checkbox.remove_class("-valid", "-invalid")
        except:
            pass

    def focus(self, scroll_visible: bool = True) -> None:
        """Focus this widget by focusing its checkbox."""
        try:
            checkbox = self.query_one("#checkbox", Checkbox)
            checkbox.focus(scroll_visible)
        except:
            pass
