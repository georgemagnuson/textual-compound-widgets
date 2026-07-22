"""
components/__init__.py
=====================
Generated: 2025-09-16.0016
Updated: 2025-10-02.1305
Purpose: Components module initialization

This module provides reusable UI components for the Textual learning project.
All components follow consistent design patterns and implement the blue/white
professional theme.

Available Components:

Basic Input Widgets:
- LabeledInput: Input widget with integrated border title labeling and auto-sanitization
- LabeledSelect: Select dropdown widget with integrated border title labeling
- LabeledSwitch: Switch widget with text label and vertical centering
- LabeledGroupSwitch: Multiple switches in a grouped container
- LabeledTextArea: Multi-line text input with embedded label design and auto-sanitization
- LabeledReadOnly: Read-only text display with embedded label design
- LabeledReadOnlyArea: Scrollable read-only text area with min/max height
- LabeledDate: Date input widget with validation and YYYY-MM-DD format

Selection Widgets:
- LabeledCheckBoxInline: Checkbox widget with inline label beside checkbox
- LabeledRadioBox: Radio button group with embedded label design

Specialized Input Widgets (with built-in validation):
- LabeledEmail: Email input with format and domain validation
- LabeledPassword: Password input with show/hide toggle and strength validation
- LabeledURL: URL input with protocol and domain validation
- LabeledPhone: Phone number input with format validation
- LabeledAge: Age input with range validation (COPPA compliant)
- LabeledLocalFileName: File path input with existence checking

Security Utilities:
- sanitizer: Content sanitization functions for defense against malicious input
  See components/SANITIZER_GUIDE.md for usage documentation

All input widgets support automatic sanitization via get_value() method by default.
"""

from .labeled_input import LabeledInput
from .labeled_select import LabeledSelect
from .labeled_switch import LabeledSwitch, LabeledGroupSwitch, SwitchRow
from .labeled_textarea import LabeledTextArea
from .labeled_readonly import LabeledReadOnly
from .labeled_readonly_area import LabeledReadOnlyArea
from .labeled_date import LabeledDate
from .labeled_checkbox_inline import LabeledCheckBoxInline
from .labeled_radiobox import LabeledRadioBox
from .labeled_email import LabeledEmail
from .labeled_password import LabeledPassword
from .labeled_url import LabeledURL
from .labeled_phone import LabeledPhone
from .labeled_age import LabeledAge
from .labeled_filename import LabeledLocalFileName

# Import sanitizer module (users can import functions from it)
from . import sanitizer

__all__ = [
    # Basic input widgets
    "LabeledInput",
    "LabeledSelect",
    "LabeledSwitch",
    "LabeledGroupSwitch",
    "SwitchRow",
    "LabeledTextArea",
    "LabeledReadOnly",
    "LabeledReadOnlyArea",
    "LabeledDate",
    # Selection widgets
    "LabeledCheckBoxInline",
    "LabeledRadioBox",
    # Specialized input widgets
    "LabeledEmail",
    "LabeledPassword",
    "LabeledURL",
    "LabeledPhone",
    "LabeledAge",
    "LabeledLocalFileName",
    # Utilities
    "sanitizer",
]
