"""
labeled_date.py
===============
Generated: 2025-09-25.1405
Purpose: LabeledDate compound widget with embedded label and date validation
"""

from datetime import date
from typing import Optional, Callable, Tuple, Union

from textual.app import ComposeResult
from textual.containers import Horizontal
from textual.message import Message
from textual.reactive import reactive
from textual.widget import Widget
from textual.widgets import Input

from .validation.validate_date import validate_date, parse_date
from .sanitizer import sanitize_for_input_widget


class LabeledDate(Widget):
    """Date input widget with embedded label and validation."""
    
    # Reactive attributes
    value = reactive("", layout=False)
    placeholder = reactive("YYYY-MM-DD", layout=False)
    valid = reactive(None, layout=False)
    
    def __init__(
        self,
        label: str,
        value: str = "",
        placeholder: str = "YYYY-MM-DD",
        required: bool = False,
        min_date: Optional[Union[str, date]] = None,
        max_date: Optional[Union[str, date]] = None,
        name: Optional[str] = None,
        id: Optional[str] = None,
        classes: Optional[str] = None,
        disabled: bool = False,
    ) -> None:
        super().__init__(name=name, id=id, classes=classes, disabled=disabled)
        
        self.label = label
        self.required = required
        self.min_date = self._parse_date_param(min_date)
        self.max_date = self._parse_date_param(max_date)
        self._custom_validator: Optional[Callable[[str], Tuple[bool, str]]] = None
        
        # Set initial values
        self.value = value
        self.placeholder = placeholder
        
        # Set border title
        self.border_title = label
    
    def _parse_date_param(self, date_param: Optional[Union[str, date]]) -> Optional[date]:
        """Parse date parameter into date object."""
        if date_param is None:
            return None
        
        if isinstance(date_param, date):
            return date_param
        
        if isinstance(date_param, str):
            return parse_date(date_param)
        
        return None
    
    def compose(self) -> ComposeResult:
        """Create the date input widget."""
        with Horizontal():
            yield Input(
                value=self.value,
                placeholder=self.placeholder,
                classes="date-input",
                id=f"{self.id}-input" if self.id else None
            )
    
    def on_mount(self) -> None:
        """Set up the widget after mounting."""
        self.input_widget = self.query_one("Input")
        
        if self.value:
            self._validate_and_update()
    
    def on_input_changed(self, message: Input.Changed) -> None:
        """Handle input changes."""
        if message.input == self.input_widget:
            self.value = message.value
            self._validate_and_update()
            self.post_message(self.Changed(self, message.value))
    
    def on_input_submitted(self, message: Input.Submitted) -> None:
        """Handle input submission."""
        if message.input == self.input_widget:
            self.post_message(self.Submitted(self, self.value))
    
    def _validate_and_update(self) -> None:
        """Validate current value and update visual state."""
        is_valid, error_message = self._validate_date(self.value)
        
        self.valid = is_valid if self.value else None
        self._update_validation_classes()
        
        self._last_error = error_message if not is_valid else ""
    
    def _validate_date(self, date_value: str) -> Tuple[bool, str]:
        """Validate the date value."""
        if not date_value.strip():
            if self.required:
                return False, "Date is required"
            return True, ""
        
        if self._custom_validator:
            return self._custom_validator(date_value)
        
        is_valid, error = validate_date(date_value, "auto")
        if not is_valid:
            return is_valid, error
        
        parsed_date = parse_date(date_value, "auto")
        if parsed_date:
            if self.min_date and parsed_date < self.min_date:
                return False, f"Date must be after {self.min_date.strftime('%Y-%m-%d')}"
            if self.max_date and parsed_date > self.max_date:
                return False, f"Date must be before {self.max_date.strftime('%Y-%m-%d')}"
        
        return True, ""
    
    def _update_validation_classes(self) -> None:
        """Update CSS classes based on validation state."""
        self.remove_class("-valid", "-invalid")

        if self.valid is True:
            self.add_class("-valid")
        elif self.valid is False:
            self.add_class("-invalid")
    
    def set_custom_validator(self, validator: Callable[[str], Tuple[bool, str]]) -> None:
        """Set a custom validation function."""
        self._custom_validator = validator
        
        if hasattr(self, 'value'):
            self._validate_and_update()
    
    def set_required(self, required: bool = True) -> None:
        """Set whether the field is required."""
        self.required = required
        self._validate_and_update()

    def validate_content(self) -> bool:
        """
        Validate the date field and update visual state.

        Returns:
            True if valid, False if invalid.
        """
        is_valid, _ = self._validate_date(self.value)
        self.valid = is_valid if self.value else None
        self._update_validation_classes()
        return is_valid

    def clear_validation(self) -> None:
        """Clear validation state and reset to neutral."""
        self.valid = None
        self._update_validation_classes()
    
    def get_date(self) -> Optional[date]:
        """Get the current value as a date object."""
        if not self.value:
            return None
        return parse_date(self.value, "auto")

    def get_value(self, sanitized: bool = True) -> str:
        """
        Get the current date value as a string with optional automatic sanitization.

        Args:
            sanitized: If True (default), sanitize the value to remove dangerous characters.
                      If False, return the raw value.

        Returns:
            The date value as string, sanitized by default for security.

        Example:
            # Get sanitized value (recommended)
            clean_value = widget.get_value()

            # Get raw value if needed
            raw_value = widget.get_value(sanitized=False)
        """
        raw_value = self.value

        if sanitized:
            return sanitize_for_input_widget(raw_value)

        return raw_value

    def set_date(self, new_date: Union[str, date]) -> None:
        """Set the date value."""
        if isinstance(new_date, date):
            self.value = new_date.strftime('%Y-%m-%d')
        else:
            self.value = new_date
        
        if hasattr(self, 'input_widget'):
            self.input_widget.value = self.value
            self._validate_and_update()
    
    def clear(self) -> None:
        """Clear the date input."""
        self.value = ""
        if hasattr(self, 'input_widget'):
            self.input_widget.value = ""
        self._validate_and_update()
    
    def focus(self, scroll_visible: bool = True) -> None:
        """Focus the date input."""
        if hasattr(self, 'input_widget'):
            self.input_widget.focus(scroll_visible)
    
    def watch_value(self, value: str) -> None:
        """React to value changes."""
        if hasattr(self, 'input_widget'):
            self.input_widget.value = value
    
    def watch_placeholder(self, placeholder: str) -> None:
        """React to placeholder changes."""
        if hasattr(self, 'input_widget'):
            self.input_widget.placeholder = placeholder
    
    class Changed(Message):
        """Posted when the date value changes."""
        
        def __init__(self, labeled_date: "LabeledDate", value: str) -> None:
            self.labeled_date = labeled_date
            self.value = value
            super().__init__()
    
    class Submitted(Message):
        """Posted when the date is submitted."""
        
        def __init__(self, labeled_date: "LabeledDate", value: str) -> None:
            self.labeled_date = labeled_date
            self.value = value
            super().__init__()


# Convenience functions for common date validation scenarios

def create_birth_date_widget(label: str = "Birth Date", id: Optional[str] = None) -> LabeledDate:
    """Create a birth date widget with appropriate validation."""
    from .validation.validate_date import validate_birth_date
    
    widget = LabeledDate(
        label=label,
        placeholder="YYYY-MM-DD",
        required=True,
        id=id
    )
    widget.set_custom_validator(validate_birth_date)
    return widget


def create_future_date_widget(label: str = "Date", min_days_ahead: int = 1,
                             id: Optional[str] = None) -> LabeledDate:
    """Create a future date widget (for appointments, events, etc.)."""
    from .validation.validate_date import validate_future_date
    
    widget = LabeledDate(
        label=label,
        placeholder="YYYY-MM-DD",
        required=True,
        id=id
    )
    
    def future_validator(value: str) -> Tuple[bool, str]:
        return validate_future_date(value, min_days_ahead)
    
    widget.set_custom_validator(future_validator)
    return widget
