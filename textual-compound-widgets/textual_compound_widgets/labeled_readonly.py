#!/usr/bin/env python3
"""
labeled_readonly.py
===================
Generated: 2025-09-23.1740
Purpose: Reusable LabeledReadOnly widget with embedded label design

This module provides a LabeledReadOnly widget that displays non-editable text
with an embedded label design consistent with other form fields.

KEY FEATURES:
- Light grey styling to indicate read-only nature
- Border for visual consistency with form fields
- Embedded label design matching LabeledInput pattern
- Suitable for displaying timestamps, IDs, calculated values

USAGE:
    from components.labeled_readonly import LabeledReadOnly
    
    readonly_field = LabeledReadOnly(
        label="Created:",
        value="2025-09-23 17:40:20",
        id="created-field"
    )
"""

from textual.widgets import Static
from textual.containers import Container
from textual.reactive import reactive
from textual.css.query import NoMatches
from .sanitizer import sanitize_for_readonly_widget


class LabeledReadOnly(Container):
    """
    A read-only text display widget with embedded label design.
    
    This widget displays non-editable text with a light grey appearance
    and maintains visual consistency with other form fields through
    similar border styling.
    """
    
    # Reactive attributes
    label = reactive("")
    value = reactive("")

    def __init__(
        self,
        label: str = "",
        value: str = "",
        name: str | None = None,
        id: str | None = None,
        classes: str | None = None,
        disabled: bool = False,
    ):
        """
        Initialize the LabeledReadOnly widget.
        
        Args:
            label: The label text to display in border title
            value: The read-only value to display
            name: Name of the widget
            id: ID of the widget  
            classes: CSS classes to apply
            disabled: Whether the widget is disabled (visual only for readonly)
        """
        super().__init__(
            name=name,
            id=id,
            classes=classes,
            disabled=disabled,
        )
        
        self.label = label
        self.value = value
        
        # Set border title to create embedded label effect
        if label:
            self.border_title = label
    
    def compose(self):
        """Create the read-only content display."""
        yield Static(
            sanitize_for_readonly_widget(str(self.value)),
            classes="readonly-content",
            id="content"
        )

    def watch_label(self, new_label: str) -> None:
        """Update the border title when label changes."""
        self.border_title = new_label if new_label else ""

    def watch_value(self, new_value: str) -> None:
        """Update the displayed value when it changes."""
        try:
            content_widget = self.query_one("#content", Static)
            content_widget.update(sanitize_for_readonly_widget(str(new_value)))
        except NoMatches:
            pass  # Widget not mounted yet
    
    def set_value(self, value: str) -> None:
        """Set the display value."""
        self.value = str(value)

    def get_value(self, sanitized: bool = True) -> str:
        """
        Get the current display value with optional automatic sanitization.

        Args:
            sanitized: If True (default), sanitize the value to remove dangerous characters.
                      If False, return the raw value.

        Returns:
            The display value, sanitized by default for security.

        Example:
            # Get sanitized value (recommended)
            clean_value = widget.get_value()

            # Get raw value if needed
            raw_value = widget.get_value(sanitized=False)
        """
        raw_value = str(self.value)

        if sanitized:
            return sanitize_for_readonly_widget(raw_value)

        return raw_value

    def set_label(self, label: str) -> None:
        """Set the label text (border title)."""
        self.label = label
