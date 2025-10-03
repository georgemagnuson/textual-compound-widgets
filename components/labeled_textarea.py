#!/usr/bin/env python3
"""
labeled_textarea.py
===================
Generated: 2025-09-23.1740
Purpose: Reusable LabeledTextArea widget with embedded label design

This module provides a LabeledTextArea widget for multi-line text input
with an embedded label design consistent with other form fields.

KEY FEATURES:
- Multi-line text input with embedded label design
- Fixed height with internal scrolling (Textual standard behavior)
- Optional/required validation support
- Label positioned in upper-left via border title
- Consistent styling with LabeledInput family

USAGE:
    from components.labeled_textarea import LabeledTextArea
    
    textarea_field = LabeledTextArea(
        label="Description:",
        value="Initial content...",
        required=True,
        id="description-field"
    )
"""

from textual.widgets import TextArea
from textual.containers import Container
from textual.reactive import reactive
from textual import on
from textual.message import Message
from .sanitizer import sanitize_for_textarea_widget

class LabeledTextArea(Container):
    """
    A multi-line text input widget with embedded label design.
    
    This widget provides a TextArea with integrated label styling
    that matches the visual design of other form fields.
    """
    
    # Reactive attributes
    label = reactive("")
    value = reactive("")
    required = reactive(False)

    def __init__(
        self,
        label: str = "",
        value: str = "",
        required: bool = False,
        placeholder: str = "",
        name: str | None = None,
        id: str | None = None,
        classes: str | None = None,
        disabled: bool = False,
    ):
        """
        Initialize the LabeledTextArea widget.
        
        Args:
            label: The label text to display in border title
            value: Initial text content
            required: Whether this field is required
            placeholder: Placeholder text to show when empty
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
        self.placeholder = placeholder
        self._original_value = value        
        # Set border title to create embedded label effect
        if label:
            border_label = f"{label} *" if required else label
            self.border_title = border_label
    
    def compose(self):
        """Create the textarea component."""
        yield TextArea(
            text=str(self.value),
            classes="textarea-content",
            id="textarea",
            disabled=self.disabled
        )
    
    def watch_label(self, new_label: str) -> None:
        """Update the border title when label changes."""
        border_label = f"{new_label} *" if self.required and new_label else new_label
        self.border_title = border_label if border_label else ""
    
    def watch_value(self, new_value: str) -> None:
        """Update the textarea content when value changes."""
        try:
            textarea = self.query_one("#textarea", TextArea)
            if textarea.text != new_value:
                textarea.text = str(new_value)
        except:
            pass  # Widget not mounted yet    
    @on(TextArea.Changed)
    def _on_textarea_changed(self, event: TextArea.Changed) -> None:
        """Handle textarea content changes."""
        event.stop()  # Prevent bubbling
        self.value = event.text_area.text
        
        # Basic validation - just check if required field has content
        if self.required:
            has_content = bool(self.value.strip())
            if has_content:
                self.remove_class("-invalid")
                self.add_class("-valid")
            else:
                self.remove_class("-valid")
                self.add_class("-invalid")
        else:
            # Non-required field - show as valid if has content
            if self.value.strip():
                self.remove_class("-invalid")
                self.add_class("-valid")
            else:
                # Remove validation classes for empty non-required field
                self.remove_class("-valid", "-invalid")
        
        # Post change message
        self.post_message(self.Changed(self, self.value))    
    class Changed(Message):
        """Posted when the textarea content changes."""
        
        def __init__(self, labeled_textarea: "LabeledTextArea", value: str) -> None:
            super().__init__()
            self.labeled_textarea = labeled_textarea
            self.value = value
    
    def set_value(self, value: str) -> None:
        """Set the textarea content."""
        self.value = str(value)
    
    def get_value(self, sanitized: bool = True) -> str:
        """
        Get the current textarea content with optional automatic sanitization.

        Args:
            sanitized: If True (default), sanitize the value to remove dangerous characters.
                      If False, return the raw value.

        Returns:
            The textarea content, sanitized by default for security.

        Example:
            # Get sanitized value (recommended)
            clean_value = widget.get_value()

            # Get raw value if needed
            raw_value = widget.get_value(sanitized=False)
        """
        try:
            textarea = self.query_one("#textarea", TextArea)
            raw_value = textarea.text
        except:
            raw_value = str(self.value)

        if sanitized:
            return sanitize_for_textarea_widget(raw_value)
        return raw_value
    
    def focus_textarea(self) -> None:
        """Focus the textarea widget."""
        try:
            textarea = self.query_one("#textarea", TextArea)
            textarea.focus()
        except:
            pass
    
    def focus(self, scroll_visible: bool = True) -> None:
        """Focus this widget by focusing its textarea."""
        self.focus_textarea()    
    def validate_content(self) -> bool:
        """Validate the textarea content."""
        if self.required:
            return bool(self.get_value().strip())
        return True  # Non-required fields are always valid
    
    def clear_validation(self) -> None:
        """Clear all validation styling."""
        self.remove_class("-valid", "-invalid")
