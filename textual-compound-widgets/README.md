# Textual Compound Widgets

**A professional compound widget library for Textual applications**

[![Python Version](https://img.shields.io/badge/python-3.8+-blue.svg)](https://python.org)
[![Textual Version](https://img.shields.io/badge/textual-0.40.0+-green.svg)](https://textual.textualize.io)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

## Overview

Textual Compound Widgets provides a comprehensive set of 17+ reusable UI components for Textual applications, featuring embedded label design, modular validation system, content sanitization, and professional styling.

## Features

✨ **17+ Professional Widgets** with embedded labels
🔍 **Specialized Validators** for common input types
🛡️ **Content Sanitization** for security
🎨 **Unified Styling System** with professional theme
⚡ **Real-time Validation** with visual feedback
📱 **Responsive Design** with auto-sizing components  

## Installation

```bash
pip install textual-compound-widgets
```

## Quick Start

```python
from textual.app import App, ComposeResult
from textual.containers import Vertical
from textual_compound_widgets import (
    LabeledInput, LabeledEmail, LabeledCheckBoxInline
)

class MyForm(App):
    CSS_PATH = "path/to/textual_compound_widgets/styles/compound_widgets.tcss"

    def compose(self) -> ComposeResult:
        with Vertical():
            yield LabeledInput(
                label="Full Name",
                placeholder="Enter your name...",
                required=True,
                id="name"
            )
            yield LabeledEmail(
                label="Email Address",
                placeholder="user@example.com",
                required=True,
                id="email"
            )
            yield LabeledCheckBoxInline(
                label="I accept the Terms and Conditions",
                value=False,
                required=True,
                id="terms"
            )

if __name__ == "__main__":
    MyForm().run()
```

## Widget Library

### Basic Input Widgets

#### LabeledInput
Text input field with embedded label in border title.

```python
from textual_compound_widgets import LabeledInput

name_input = LabeledInput(
    label="Full Name",
    placeholder="Enter your name...",
    type="text",  # or "integer", "number"
    id="name"
)
```

#### LabeledSelect
Dropdown selection with embedded label.

```python
from textual_compound_widgets import LabeledSelect

country_select = LabeledSelect(
    label="Country",
    options=[
        ("Select country...", ""),
        ("United States", "us"),
        ("Canada", "ca"),
    ],
    id="country"
)
```

#### LabeledTextArea
Multi-line text input with embedded label.

```python
from textual_compound_widgets import LabeledTextArea

description = LabeledTextArea(
    label="Description",
    value="Enter description...",
    required=True,
    id="description"
)
```

#### LabeledReadOnly
Display-only field with embedded label.

```python
from textual_compound_widgets import LabeledReadOnly

status = LabeledReadOnly(
    label="Status",
    value="Active",
    id="status"
)
```

#### LabeledReadOnlyArea
Scrollable read-only text area with min/max height.

```python
from textual_compound_widgets import LabeledReadOnlyArea

info = LabeledReadOnlyArea(
    label="Information",
    value="Long text content...",
    id="info"
)
```

#### LabeledDate
Date input with YYYY-MM-DD format validation.

```python
from textual_compound_widgets import LabeledDate

birthdate = LabeledDate(
    label="Birth Date",
    placeholder="YYYY-MM-DD",
    required=True,
    id="birthdate"
)
```

### Boolean/Selection Widgets

#### LabeledCheckBoxInline
Compact checkbox with inline label (no outer border).

```python
from textual_compound_widgets import LabeledCheckBoxInline

terms = LabeledCheckBoxInline(
    label="I accept the Terms and Conditions",
    value=False,
    required=True,
    id="terms"
)
```

**Note:** LabeledCheckBoxInline is more compact than LabeledSwitch and ideal for forms with multiple boolean inputs.

#### LabeledSwitch
Individual toggle switch with border title.

```python
from textual_compound_widgets import LabeledSwitch

notifications = LabeledSwitch(
    label="Email Notifications",
    value=True,
    id="notifications"
)
```

#### LabeledGroupSwitch
Multiple switches in a grouped layout.

```python
from textual_compound_widgets import LabeledGroupSwitch

notification_group = LabeledGroupSwitch(
    group_title="Notification Settings",
    switches=[
        ("Email Notifications", True, "email-notif"),
        ("Push Notifications", False, "push-notif"),
        ("SMS Alerts", True, "sms-alerts"),
    ]
)
```

#### LabeledRadioBox
Radio button group for single selection.

```python
from textual_compound_widgets import LabeledRadioBox

gender = LabeledRadioBox(
    label="Gender",
    options=[
        ("Male", "male"),
        ("Female", "female"),
        ("Other", "other"),
    ],
    required=True,
    id="gender"
)
```

### Specialized Input Widgets

#### LabeledEmail
Email input with built-in validation.

```python
from textual_compound_widgets import LabeledEmail

email = LabeledEmail(
    label="Email Address",
    placeholder="user@example.com",
    required=True,
    id="email"
)
```

#### LabeledPassword
Password input with show/hide toggle.

```python
from textual_compound_widgets import LabeledPassword

password = LabeledPassword(
    label="Password",
    placeholder="Enter password...",
    required=True,
    id="password"
)
```

#### LabeledURL
URL input with protocol validation.

```python
from textual_compound_widgets import LabeledURL

website = LabeledURL(
    label="Website",
    placeholder="https://example.com",
    id="website"
)
```

#### LabeledPhone
Phone number input with format validation.

```python
from textual_compound_widgets import LabeledPhone

phone = LabeledPhone(
    label="Phone Number",
    placeholder="(555) 123-4567",
    id="phone"
)
```

#### LabeledAge
Age input with range validation (COPPA compliant: 13-120).

```python
from textual_compound_widgets import LabeledAge

age = LabeledAge(
    label="Age",
    placeholder="Enter your age",
    required=True,
    id="age"
)
```

#### LabeledLocalFileName
File path input with existence checking.

```python
from textual_compound_widgets import LabeledLocalFileName

file_path = LabeledLocalFileName(
    label="Configuration File",
    placeholder="/path/to/file",
    id="config_file"
)
```

## Validation System

The package includes comprehensive validation modules:

### Email Validation
```python
from textual_compound_widgets.validation import validate_email

is_valid, error = validate_email("user@example.com")
if not is_valid:
    print(f"Email error: {error}")
```

### Name Validation
```python
from textual_compound_widgets.validation import validate_name

# Validates length (2-100 chars), format, characters
is_valid, error = validate_name("John Doe")
```

### Age Validation
```python
from textual_compound_widgets.validation.validate_age import validate_service_age

# COPPA compliant: validates 13-120 years, numeric input
is_valid, error = validate_service_age("25")
```

### Available Validators
- **validate_email**: Email format, domain, length validation
- **validate_name**: Name format, length, character validation
- **validate_age**: Age range validation with COPPA compliance
- **validate_phone**: Phone number format validation (US/International)
- **validate_password**: Password strength validation
- **validate_url**: URL format and protocol validation

## Styling

### Using the Default Styles

```python
from textual.app import App
from textual_compound_widgets import LabeledInput

class MyApp(App):
    # Point to the package's TCSS file
    CSS_PATH = "textual_compound_widgets/styles/compound_widgets.tcss"
    
    def compose(self) -> ComposeResult:
        yield LabeledInput(label="Name", id="name")
```

### Custom Styling

You can override the default styles by creating your own TCSS file:

```css
/* custom_styles.tcss */
LabeledInput {
    border: solid #ff6b6b;  /* Custom red border */
    margin: 2 0;
}

LabeledInput:focus-within {
    border: solid #51cf66;  /* Custom green focus */
}
```

## Validation States

All input widgets support visual validation states:

- **Blue Border**: Neutral state (not yet interacted)
- **Red Border**: Invalid state (validation failed) 
- **Green Border**: Valid state (validation passed)

## Real-time Validation

```python
from textual_compound_widgets import LabeledInput
from textual_compound_widgets.validation import validate_email

def setup_validation():
    email_field = self.query_one("#email", LabeledInput)
    
    # Set up real-time validation
    email_field.set_custom_validator(validate_email)
    email_field.set_required(True)
    
    # Validation happens automatically as user types
```

## Advanced Usage

### Form Validation

```python
from textual_compound_widgets.validation import (
    validate_email, validate_name, validate_phone
)

def validate_form(self):
    results = []
    
    # Validate name
    name_value = self.query_one("#name", LabeledInput).value
    is_valid, error = validate_name(name_value)
    if not is_valid:
        results.append(f"Name: {error}")
    
    # Validate email
    email_value = self.query_one("#email", LabeledInput).value  
    is_valid, error = validate_email(email_value)
    if not is_valid:
        results.append(f"Email: {error}")
    
    return results
```

### Event Handling

```python
from textual import on
from textual_compound_widgets import LabeledInput, LabeledSwitch

class MyApp(App):
    @on(LabeledInput.Changed)
    def handle_input_change(self, event: LabeledInput.Changed):
        print(f"Input {event.input.id} changed to: {event.value}")
    
    @on(LabeledSwitch.Changed)
    def handle_switch_change(self, event: LabeledSwitch.Changed):
        print(f"Switch {event.labeled_switch.id} is now: {event.value}")
```

## Requirements

- Python 3.8+
- Textual 0.40.0+

## License

MIT License - see LICENSE file for details.

## Contributing

This is a stable library extracted from a larger Textual learning project. The widgets are production-ready and well-tested.

## Support

For issues, questions, or contributions, please visit:
https://github.com/georgemagnuson/textual-compound-widgets

---

**Built with ❤️ using Textual - The Modern Python TUI Framework**
