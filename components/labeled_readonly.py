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
    
    # Light grey theme CSS for read-only appearance
    DEFAULT_CSS = """
    LabeledReadOnly {
        height: 3;
        margin: 1 0;
        padding: 0;
        border: solid #d1d5db;  /* Light grey border */
        background: #f9fafb;    /* Very light grey background */
    }
    
    LabeledReadOnly .readonly-content {
        width: 100%;
        height: 100%;
        padding: 0 1;
        content-align: left middle;
        color: #6b7280;         /* Medium grey text */
        background: transparent;
    }
    """
    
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
            str(self.value), 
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
            content_widget.update(str(new_value))
        except:
            pass  # Widget not mounted yet
    
    def set_value(self, value: str) -> None:
        """Set the display value."""
        self.value = str(value)
    
    def get_value(self) -> str:
        """Get the current display value."""
        return str(self.value)
    
    def set_label(self, label: str) -> None:
        """Set the label text (border title)."""
        self.label = label
