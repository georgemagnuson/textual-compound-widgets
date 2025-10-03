#!/usr/bin/env python3
"""
labeled_input.py
================
Generated: 2025-09-16.0016
Updated: 2025-09-17.1754
Purpose: Reusable LabeledInput widget with border title pattern and robust validation

This module provides a LabeledInput widget that combines an Input field with
a border title for compact, professional form field display.

KEY FEATURES:
- Border title labeling for space efficiency
- Blue/white professional theme  
- Component classes-based validation system with proper placeholder detection
- Standard Input API compatibility
- Focus management and event delegation

VALIDATION STATE MACHINE:
- Blue border (Neutral): Before any field interaction, after Clear Form
- Green border (Valid): Field has valid content OR is empty+not-required
- Red border (Invalid): Field is empty+required OR has invalid format

VALIDATION TRIGGERS:
1. Enter field (tab/click) → Exit field (blur) → Validate
2. Clear Form button → All fields reset to blue
3. Validate Fields button → Validate all fields regardless of interaction
4. Submit Profile button → Validate all fields before submission

PLACEHOLDER DETECTION:
Uses Textual's component classes to distinguish between placeholder text
and actual user input via the "input--placeholder" class.

USAGE:
    from components.labeled_input import LabeledInput
    
    labeled_input = LabeledInput(
        label="Name",
        placeholder="Enter your name...",
        id="name-field"
    )
"""

from textual.widgets import Input
from textual.reactive import reactive
from textual import on
from .sanitizer import sanitize_for_input_widget


class LabeledInput(Input):
    """
    An Input widget with an integrated border title label.
    
    This widget extends the standard Input widget to include a border title
    that serves as the field label, creating a compact and professional
    form field appearance.
    """
    
    # Reactive attribute for the label
    label = reactive("")

    def __init__(
        self,
        label: str = "",
        placeholder: str = "",
        value: str = "",
        password: bool = False,
        restrict: str | None = None,
        type: str = "text",
        max_length: int = 0,
        validators: list | None = None,
        validate_on: list | None = None,
        name: str | None = None,
        id: str | None = None,
        classes: str | None = None,
        disabled: bool = False,
    ):
        """
        Initialize the LabeledInput widget.
        
        Args:
            label: The text to display in the border title
            placeholder: Placeholder text for the input field
            value: Initial value of the input
            password: Whether to mask the input (password field)
            restrict: Regex pattern to restrict input characters
            type: Input type hint ("text", "integer", "number")
            max_length: Maximum length of input (0 = unlimited)
            validators: List of validators for the input
            validate_on: List of events to trigger validation
            name: Name of the widget
            id: ID of the widget  
            classes: CSS classes to apply
            disabled: Whether the widget is disabled
        """
        super().__init__(
            placeholder=placeholder,
            value=value,
            password=password,
            restrict=restrict,
            type=type,
            max_length=max_length,
            validators=validators,
            validate_on=validate_on,
            name=name,
            id=id,
            classes=classes,
            disabled=disabled,
        )
        
        self.label = label
        
        # Simple state tracking for clear validation logic
        self._is_required = True  # Default to required
        self._has_been_focused = False  # Track if user ever entered this field
    
    def on_mount(self) -> None:
        """Set up the border title when the widget is mounted."""
        super().on_mount()
        if self.label:
            self.border_title = self.label
            self.styles.border_title_align = "left"
    
    def watch_label(self, new_label: str) -> None:
        """Update the border title when the label changes."""
        self.border_title = new_label
    
    def is_showing_placeholder(self) -> bool:
        """
        Check if the input is currently showing placeholder text vs actual user input.
        
        Uses multiple detection methods for reliability:
        1. Component classes (if available)
        2. Value comparison fallback
        3. Focus/interaction tracking
        """
        # Method 1: Check component classes (primary)
        if self.has_class("input--placeholder"):
            return True
            
        # Method 2: Value comparison fallback (more reliable)
        # If field is empty or contains only placeholder text
        if not self.value.strip():
            return True
            
        # Method 3: Check if value exactly matches placeholder
        if self.value.strip() == self.placeholder.strip():
            return True
            
        return False
    
    def has_actual_user_content(self) -> bool:
        """
        Check if field has actual user content (not placeholder text).
        
        Returns True if user has entered content, False if empty or showing placeholder.
        """
        # If showing placeholder, definitely no user content
        if self.is_showing_placeholder():
            return False
            
        # If has non-empty value that's different from placeholder, it's user content
        return bool(self.value.strip()) and self.value.strip() != self.placeholder.strip()
    
    def on_focus(self) -> None:
        """Track when user enters this field."""
        self._has_been_focused = True
    
    def on_blur(self) -> None:
        """Validate field when user exits (loses focus)."""
        # Only validate if user has focused this field (entered it)
        if self._has_been_focused:
            # Run validation first
            self._validate_field()
            
            # Force override any built-in validation classes that might conflict
            self.call_after_refresh(self._ensure_validation_state_applied)
    
    def _ensure_validation_state_applied(self) -> None:
        """Ensure our validation state is applied after any built-in validation."""
        # This gets called after Textual's built-in validation
        # Re-apply our validation to override any conflicting states
        if self._has_been_focused:
            self._validate_field()
    
    def _validate_field(self) -> bool:
        """
        Core validation logic using component classes for placeholder detection:
        - Empty + Required = Invalid (red)
        - Empty + Not Required = Valid (green) 
        - Has Content + Invalid Format = Invalid (red)
        - Has Content + Valid Format = Valid (green)
        
        Uses Textual's component classes to distinguish placeholder vs actual input.
        Returns True if valid, False if invalid.
        """
        # FIXED: Use component classes to detect actual user content vs placeholder
        has_actual_content = self.has_actual_user_content()
        is_truly_empty = not has_actual_content
        
        # Debug: Let's see what's happening with each field  
        classes = [cls for cls in self.classes if "input" in cls]  # Get all input-related classes
        print(f"Field {self.id}: value='{self.value}', placeholder='{self.placeholder}', is_showing_placeholder={self.is_showing_placeholder()}, has_actual_content={has_actual_content}, required={self._is_required}, classes={classes}")
        
        if is_truly_empty and self._is_required:
            # Empty required field = invalid
            self.set_error_message("This field is required")
            return False
        elif is_truly_empty and not self._is_required:
            # Empty optional field = valid  
            self.set_success_message("Valid")
            return True
        else:
            # Has actual content - apply custom validation rules if available
            is_valid, error_message = self._validate_with_custom_rules()
            
            if is_valid:
                self.set_success_message("Valid")
                return True
            else:
                self.set_error_message(error_message or "Invalid format")
                return False
    
    def _validate_content_format(self) -> bool:
        """
        Override this method in subclasses for specific content validation.
        Default implementation: any non-empty content is valid.
        For comprehensive validation, override this method.
        """
        return bool(self.value.strip())
    
    def set_custom_validator(self, validator_func) -> None:
        """Allow setting a custom validation function that matches Submit button logic."""
        self._custom_validator = validator_func
    
    def _validate_with_custom_rules(self) -> tuple[bool, str]:
        """
        Apply custom validation rules if set, otherwise use default.
        Uses component classes to get actual user input (not placeholder).
        Returns (is_valid, error_message).
        """
        # Get actual user input using component classes detection
        actual_value = ""
        if self.has_actual_user_content():
            actual_value = self.value.strip()
        
        if hasattr(self, '_custom_validator') and self._custom_validator:
            return self._custom_validator(actual_value)
        else:
            # Default validation - just check if non-empty
            is_valid = bool(actual_value)
            error_message = "This field is required" if not is_valid else ""
            return is_valid, error_message
    
    def set_validation_state(self, state: str) -> None:
        """
        Set the visual validation state of the input.
        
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
    
    def validate_on_blur(self) -> None:
        """Legacy method - calls the new validation system."""
        return self._validate_field()
    
    def validate_content(self) -> bool:
        """Force validation regardless of focus state (for Validate Fields button)."""
        return self._validate_field()
    
    def force_validate(self) -> bool:
        """Force validation (for Submit/Validate buttons) - same as validate_content."""
        return self._validate_field()
    
    def set_required(self, required: bool = True) -> None:
        """Mark field as required for validation."""
        self._is_required = required
    
    def reset_to_neutral(self) -> None:
        """Reset field to neutral state (blue border, no validation)."""
        self._has_been_focused = False
        self.clear_status()
    
    def clear_and_reset(self) -> None:
        """Clear the field content and reset to neutral state (for Clear Form button)."""
        self.value = ""
        self.reset_to_neutral()
    
    def is_in_neutral_state(self) -> bool:
        """Check if field is in neutral state (blue border)."""
        return not self._has_been_focused
    
    def is_valid(self) -> bool:
        """Check if field content is valid without changing visual state."""
        # Use component classes approach - same logic as _validate_field but don't change visual state
        has_actual_content = self.has_actual_user_content()
        is_truly_empty = not has_actual_content

        if is_truly_empty and self._is_required:
            return False
        elif is_truly_empty and not self._is_required:
            return True
        else:
            # Check with custom validation rules
            is_valid, _ = self._validate_with_custom_rules()
            return is_valid

    def get_value(self, sanitized: bool = True) -> str:
        """
        Get the input value with optional automatic sanitization.

        Args:
            sanitized: If True (default), sanitize the value to remove dangerous characters.
                      If False, return the raw value.

        Returns:
            The input value, sanitized by default for security.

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
