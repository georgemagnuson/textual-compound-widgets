#!/usr/bin/env python3
"""
labeled_readonly_area.py
=========================
Generated: 2025-10-02
Purpose: Reusable LabeledReadOnlyArea widget with scrollable content

This module provides a LabeledReadOnlyArea widget for displaying longer
read-only text content with automatic scrolling when content exceeds max height.

KEY FEATURES:
- Light grey styling to indicate read-only nature
- Auto height with min/max constraints
- Automatic scrollbar when content exceeds max-height
- Embedded label design matching other labeled widgets
- Perfect for instructions, descriptions, and longer read-only content

USAGE:
    from components.labeled_readonly_area import LabeledReadOnlyArea

    readonly_area = LabeledReadOnlyArea(
        label="Instructions:",
        value="Long instructional text that may span multiple lines...",
        min_height=3,
        max_height=10,
        id="instructions-field"
    )
"""

from textual.widgets import Static
from textual.containers import VerticalScroll
from textual.reactive import reactive
from textual.css.query import NoMatches
from .sanitizer import sanitize_for_readonly_area_widget


class LabeledReadOnlyArea(VerticalScroll):
    """
    A read-only text display widget with scrollable content area.

    This widget displays non-editable text with auto-height and scrolling.
    Content automatically expands up to max-height, then shows scrollbar.
    """

    # Reactive attributes
    label = reactive("")
    value = reactive("")
    min_height = reactive(3)
    max_height = reactive(10)

    def __init__(
        self,
        label: str = "",
        value: str = "",
        min_height: int = 3,
        max_height: int = 10,
        name: str | None = None,
        id: str | None = None,
        classes: str | None = None,
        disabled: bool = False,
    ):
        """
        Initialize the LabeledReadOnlyArea widget.

        Args:
            label: The label text to display in border title
            value: The read-only value to display
            min_height: Minimum height in lines (default: 3)
            max_height: Maximum height in lines (default: 10)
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
        self.min_height = min_height
        self.max_height = max_height

        # Set border title to create embedded label effect
        if label:
            self.border_title = label

        # Apply custom height constraints
        self.styles.min_height = min_height
        self.styles.max_height = max_height

    def compose(self):
        """Create the read-only content display."""
        yield Static(
            sanitize_for_readonly_area_widget(str(self.value)),
            classes="readonly-area-content",
            id="content"
        )

    def watch_label(self, new_label: str) -> None:
        """Update the border title when label changes."""
        self.border_title = new_label if new_label else ""

    def watch_value(self, new_value: str) -> None:
        """Update the displayed value when it changes."""
        try:
            content_widget = self.query_one("#content", Static)
            content_widget.update(sanitize_for_readonly_area_widget(str(new_value)))
        except NoMatches:
            pass  # Widget not mounted yet

    def watch_min_height(self, new_min_height: int) -> None:
        """Update min-height when it changes."""
        self.styles.min_height = new_min_height

    def watch_max_height(self, new_max_height: int) -> None:
        """Update max-height when it changes."""
        self.styles.max_height = new_max_height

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
            Newlines are preserved for multi-line content.

        Example:
            # Get sanitized value (recommended)
            clean_value = widget.get_value()

            # Get raw value if needed
            raw_value = widget.get_value(sanitized=False)
        """
        raw_value = str(self.value)

        if sanitized:
            return sanitize_for_readonly_area_widget(raw_value)

        return raw_value

    def set_label(self, label: str) -> None:
        """Set the label text (border title)."""
        self.label = label

    def set_heights(self, min_height: int, max_height: int) -> None:
        """Set both min and max heights."""
        self.min_height = min_height
        self.max_height = max_height
