"""
textual_compound_widgets
========================
Generated: 2025-09-24.1901
Updated: 2025-10-03
Purpose: Professional compound widget library for Textual applications

A comprehensive library of reusable compound widgets featuring embedded label design,
modular validation system, professional styling, and automatic sanitization.

Quick Start:
    from textual_compound_widgets import (
        LabeledInput, LabeledSelect, LabeledSwitch,
        LabeledTextArea, LabeledReadOnly, LabeledGroupSwitch,
        LabeledDate, LabeledEmail, LabeledPassword
    )

    # Create a form input with embedded label
    name_input = LabeledInput(
        label="Full Name",
        placeholder="Enter your name...",
        id="name"
    )

    # Apply validation
    from textual_compound_widgets.validation import validate_name
    name_input.set_custom_validator(validate_name)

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
- LabeledCheckBoxInline: Compact checkbox with inline label (no outer border)
- LabeledRadioBox: Radio button group with embedded label design

Note: LabeledCheckBoxInline provides a more compact alternative to LabeledSwitch for boolean inputs.

Specialized Input Widgets (with built-in validation):
- LabeledEmail: Email input with format and domain validation
- LabeledPassword: Password input with show/hide toggle and strength validation
- LabeledURL: URL input with protocol and domain validation
- LabeledPhone: Phone number input with format validation
- LabeledAge: Age input with range validation (COPPA compliant)
- LabeledLocalFileName: File path input with existence checking

Security Utilities:
- sanitizer: Content sanitization functions for defense against malicious input
  All input widgets support automatic sanitization via get_value() method by default.

Validation:
    - validate_email: Email format validation
    - validate_name: Name format and length validation
    - validate_age: Age range validation (COPPA compliant)
    - validate_phone: Phone number validation
    - validate_password: Password strength validation
    - validate_url: URL format validation

Styling:
    The package includes professional TCSS styling that can be loaded in your app:

    class MyApp(App):
        CSS_PATH = "path/to/textual_compound_widgets/styles/compound_widgets.tcss"
"""

__version__ = "1.0.0"
__author__ = "George Magnuson"
__email__ = "george@example.com"
__description__ = "Professional compound widget library for Textual framework"

# Import all widgets for easy access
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

# Import validation and sanitizer as submodules
from . import validation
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

    # Validation module
    "validation",

    # Sanitizer module
    "sanitizer",

    # Package info
    "__version__",
    "__author__",
    "__email__",
    "__description__",
]