#!/usr/bin/env python3
"""
labeled_select.py
=================
Generated: 2025-09-16.0027
Purpose: Reusable LabeledSelect widget with border title pattern

This module provides a LabeledSelect widget that combines a Select dropdown with
a border title for compact, professional form field display.

KEY FEATURES:
- Border title labeling for space efficiency
- Blue/white professional theme matching LabeledInput
- Status-based color feedback
- Standard Select API compatibility
- Options as tuples (display, value) or simple values

USAGE:
    from components.labeled_select import LabeledSelect
    
    labeled_select = LabeledSelect(
        label="Country",
        options=[("United States", "US"), ("Canada", "CA"), ("United Kingdom", "UK")],
        id="country-field"
    )
"""

from typing import Generic, TypeVar, Iterable, Union
from rich.console import RenderableType
from textual.widgets import Select
from textual.reactive import reactive
from .sanitizer import sanitize_for_input_widget

# Type variable for Select values
SelectType = TypeVar("SelectType")


class LabeledSelect(Select[SelectType], Generic[SelectType]):
    """
    A Select widget with an integrated border title label.
    
    This widget extends the standard Select widget to include a border title
    that serves as the field label, creating a compact and professional
    form field appearance.
    """
    
    # Reactive attribute for the label
    label = reactive("")

    def __init__(
        self,
        label: str = "",
        options: Iterable[tuple[RenderableType, SelectType]] | None = None,
        prompt: str = "Select...",
        allow_blank: bool = True,
        value=Select.BLANK,
        name: str | None = None,
        id: str | None = None,
        classes: str | None = None,
        disabled: bool = False,
    ):
        """
        Initialize the LabeledSelect widget.
        
        Args:
            label: The text to display in the border title
            options: Iterable of (display, value) tuples for dropdown options
            prompt: Text to show when no selection is made
            allow_blank: Whether to allow no selection (Select.BLANK)
            value: Initial selected value
            name: Name of the widget
            id: ID of the widget  
            classes: CSS classes to apply
            disabled: Whether the widget is disabled
        """
        super().__init__(
            options=options or [],
            prompt=prompt,
            allow_blank=allow_blank,
            value=value,
            name=name,
            id=id,
            classes=classes,
            disabled=disabled,
        )
        
        self.label = label
    
    @classmethod
    def from_values(
        cls,
        label: str,
        values: Iterable[str],
        prompt: str = "Select...",
        allow_blank: bool = True,
        value=Select.BLANK,
        name: str | None = None,
        id: str | None = None,
        classes: str | None = None,
        disabled: bool = False,
    ):
        """
        Create a LabeledSelect from a simple list of string values.
        
        This is a convenience method for when display text and values are the same.
        
        Args:
            label: The text to display in the border title
            values: Iterable of string values (used for both display and value)
            prompt: Text to show when no selection is made
            allow_blank: Whether to allow no selection
            value: Initial selected value
            name: Name of the widget
            id: ID of the widget
            classes: CSS classes to apply
            disabled: Whether the widget is disabled
        """
        options = [(str(value), value) for value in values]
        return cls(
            label=label,
            options=options,
            prompt=prompt,
            allow_blank=allow_blank,
            value=value,
            name=name,
            id=id,
            classes=classes,
            disabled=disabled,
        )
    
    def on_mount(self) -> None:
        """Set up the border title when the widget is mounted."""
        if self.label:
            self.border_title = self.label
            self.styles.border_title_align = "left"
    
    def watch_label(self, new_label: str) -> None:
        """Update the border title when the label changes."""
        self.border_title = new_label
    
    def set_validation_state(self, state: str) -> None:
        """
        Set the visual validation state of the select.
        
        Args:
            state: Validation state ("valid", "invalid", "neutral")
        """
        # Remove existing validation classes
        self.remove_class("-valid", "-invalid")
        
        # Add new validation class
        if state == "valid":
            self.add_class("-valid")
        elif state == "invalid":
            self.add_class("-invalid")
    
    def set_error_message(self, message: str = "") -> None:
        """
        Set an error message in the border subtitle.
        
        Args:
            message: Error message to display (empty to clear)
        """
        if message:
            self.border_subtitle = f"Error: {message}"
            self.set_validation_state("invalid")
        else:
            self.border_subtitle = ""
            self.set_validation_state("neutral")
    
    def set_success_message(self, message: str = "") -> None:
        """
        Set a success message in the border subtitle.
        
        Args:
            message: Success message to display (empty to clear)
        """
        if message:
            self.border_subtitle = message
            self.set_validation_state("valid")
        else:
            self.border_subtitle = ""
            self.set_validation_state("neutral")
    
    def clear_status(self) -> None:
        """Clear all status messages and reset to neutral state."""
        self.border_subtitle = ""
        self.set_validation_state("neutral")
    
    def on_blur(self) -> None:
        """Validate field when it loses focus (user tabs away)."""
        self.validate_on_blur()
    
    def validate_on_blur(self) -> None:
        """Perform validation when field loses focus."""
        has_selection = self.is_valid_selection()
        
        if not has_selection and getattr(self, '_is_required', True):
            # No selection in required field = red border + error message
            self.set_error_message("Please make a selection")
        elif has_selection:
            # Has selection = green border + success message
            self.set_success_message("Valid")
        # If not required and no selection, do nothing (stay blue/neutral)
    
    def validate_content(self) -> bool:
        """Validate current selection and update visual state. Returns True if valid."""
        has_selection = self.is_valid_selection()
        
        if not has_selection and getattr(self, '_is_required', True):
            self.set_error_message("Please make a selection")
            return False
        elif has_selection:
            self.set_success_message("Valid")
            return True
        else:
            # Not required and no selection = neutral state (blue border)
            return True
    
    def set_required(self, required: bool = True) -> None:
        """Mark field as required for blur validation."""
        self._is_required = required
    
    def is_valid_selection(self) -> bool:
        """
        Check if a valid selection has been made.
        
        Returns:
            True if a value is selected (not blank), False otherwise
        """
        return not self.is_blank()
    
    def set_options_from_dict(self, options_dict: dict) -> None:
        """
        Set options from a dictionary where keys are values and values are display text.

        Args:
            options_dict: Dictionary mapping values to display text
        """
        options = [(display_text, value) for value, display_text in options_dict.items()]
        self.set_options(options)

    def get_value(self, sanitized: bool = True) -> SelectType:
        """
        Get the selected value with optional automatic sanitization.

        Args:
            sanitized: If True (default), sanitize string values to remove dangerous characters.
                      If False, return the raw value.

        Returns:
            The selected value, sanitized by default if it's a string.

        Example:
            # Get sanitized value (recommended)
            clean_value = widget.get_value()

            # Get raw value if needed
            raw_value = widget.get_value(sanitized=False)
        """
        raw_value = self.value

        # Only sanitize if it's a string and sanitized=True
        if sanitized and isinstance(raw_value, str):
            return sanitize_for_input_widget(raw_value)

        return raw_value
