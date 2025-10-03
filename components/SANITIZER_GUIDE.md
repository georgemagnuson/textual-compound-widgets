# Sanitizer Security Guide

## Overview

The `sanitizer.py` module provides security utilities to protect against malicious content in widgets. It uses a **defense-in-depth** approach with sanitization at multiple layers.

## Security Threat Model

### Terminal-Specific Risks

1. **ANSI Escape Sequences**
   - Can manipulate terminal display (colors, cursor position)
   - Example: `\x1b[2J` clears the screen
   - Example: `\x1b[10;10H` moves cursor

2. **Control Characters**
   - Null bytes (`\x00`), bell (`\x07`), etc.
   - Can cause unexpected terminal behavior

3. **Non-Printable Unicode**
   - Zero-width spaces, directional marks
   - Can hide malicious content or manipulate display

## Architecture

### Defense Layers

```
User Input → Input Widget Sanitization → Application Logic → Display Widget Sanitization → Terminal
              (Primary Defense)                                (Secondary Defense)
```

1. **Input Widgets** (LabeledInput, LabeledTextArea)
   - Receive direct user keyboard input
   - **Primary defense layer**
   - Use strict sanitization

2. **Application Layer**
   - Validate business logic
   - Sanitize data from external sources (databases, APIs)

3. **Read-Only Widgets** (LabeledReadOnly, LabeledReadOnlyArea)
   - Display application-controlled data
   - **Secondary defense layer** (safety net)
   - Use moderate sanitization

## Usage

### Basic Functions

```python
from components.sanitizer import sanitize_input, sanitize_display

# For user input (strict - removes all control chars including newlines)
clean_text = sanitize_input(user_typed_text)

# For display (moderate - can allow newlines for multi-line widgets)
clean_display = sanitize_display(system_text, allow_newlines=True)
```

### Widget-Specific Convenience Functions

```python
from components.sanitizer import (
    sanitize_for_input_widget,        # LabeledInput
    sanitize_for_textarea_widget,     # LabeledTextArea
    sanitize_for_readonly_widget,     # LabeledReadOnly
    sanitize_for_readonly_area_widget # LabeledReadOnlyArea
)

# Single-line input
clean = sanitize_for_input_widget(text)

# Multi-line input (allows newlines)
clean = sanitize_for_textarea_widget(text)

# Single-line display
clean = sanitize_for_readonly_widget(text)

# Multi-line display (allows newlines)
clean = sanitize_for_readonly_area_widget(text)
```

## Integration Examples

### Option 1: Sanitize at Input (Recommended)

```python
from components import LabeledInput
from components.sanitizer import sanitize_for_input_widget

# Get user input
name_widget = LabeledInput(label="Name", id="name")
user_name = name_widget.get_value()

# Sanitize before processing
clean_name = sanitize_for_input_widget(user_name)

# Use clean data
database.save(clean_name)
```

### Option 2: Sanitize at Display

```python
from components import LabeledReadOnly
from components.sanitizer import sanitize_for_readonly_widget

# Get data from database
user_data = database.get_user()

# Sanitize before display (safety net)
clean_data = sanitize_for_readonly_widget(user_data.name)

# Display clean data
readonly = LabeledReadOnly(label="Name", value=clean_data)
```

### Option 3: Integrate into Widget (Future)

Widgets could optionally call sanitizer internally:

```python
class LabeledInput(Container):
    def get_value(self) -> str:
        raw_value = self.input_widget.value
        # Optional: auto-sanitize on retrieval
        return sanitize_for_input_widget(raw_value)
```

## What Gets Removed?

### Strict Sanitization (Input Widgets)

Removes:
- ✓ ANSI escape sequences (`\x1b[...`)
- ✓ All control characters (including `\n`, `\t`)
- ✓ Null bytes (`\x00`)
- ✓ Non-printable Unicode
- ✓ Zero-width characters

Preserves:
- ✓ Regular spaces
- ✓ Alphanumeric characters
- ✓ Common punctuation

### Moderate Sanitization (Display Widgets)

Removes:
- ✓ ANSI escape sequences
- ✓ Dangerous control characters
- ✓ Non-printable Unicode

Can Preserve (configurable):
- ✓ Newlines (`\n`) - for multi-line widgets
- ✓ Tabs (`\t`) - for formatting
- ✓ Spaces

## When to Use

### ✅ Always Sanitize

- User input from forms
- Data from external APIs
- Database content from untrusted sources
- File uploads or imports
- URL parameters or query strings

### ⚠️ Consider Sanitizing

- Data from your own database (defense in depth)
- System-generated messages
- Configuration values

### ⛔ Don't Sanitize

- Trusted hardcoded strings
- Pre-validated system constants

## Example: Complete Form Flow

```python
from textual.app import App
from components import LabeledInput, LabeledReadOnly
from components.sanitizer import sanitize_for_input_widget, sanitize_for_readonly_widget

class SecureFormApp(App):
    def compose(self):
        # Input widget (user types here)
        yield LabeledInput(label="Username", id="username")

        # Display widget (shows stored data)
        yield LabeledReadOnly(label="Last Login", id="last-login")

    def on_button_pressed(self):
        # Get user input
        username = self.query_one("#username").get_value()

        # Sanitize user input (PRIMARY DEFENSE)
        clean_username = sanitize_for_input_widget(username)

        # Save to database
        self.database.save_user(clean_username)

        # Later: retrieve and display
        stored_username = self.database.get_user()

        # Sanitize before display (SECONDARY DEFENSE)
        safe_display = sanitize_for_readonly_widget(stored_username)

        # Update display
        self.query_one("#last-login").set_value(safe_display)
```

## Advanced Options

### Max Length Enforcement

```python
# Limit to 50 characters
clean = sanitize_input(text, max_length=50)
```

### Validation Without Modification

```python
from components.sanitizer import validate_safe_string

# Check if string is safe without changing it
if validate_safe_string(user_input):
    process(user_input)
else:
    show_error("Input contains dangerous characters")
```

### Custom Sanitization

```python
from components.sanitizer import sanitize_display

# Allow newlines but not tabs
clean = sanitize_display(text, allow_newlines=True, allow_tabs=False)
```

## Testing

Run the test suite to verify sanitization:

```bash
cd components
python sanitizer_test.py
```

## Security Best Practices

1. **Defense in Depth**: Sanitize at multiple layers (input AND display)
2. **Fail Secure**: When in doubt, sanitize
3. **Principle of Least Privilege**: Only allow what's needed (e.g., newlines only for multi-line widgets)
4. **Validate Early**: Sanitize as close to input source as possible
5. **Test Thoroughly**: Use the test suite and add your own test cases

## Future Enhancements

Potential improvements:
- [ ] Optional auto-sanitization in widget `set_value()` methods
- [ ] Configuration flag to enable/disable sanitization per widget
- [ ] Logging of sanitization events for security auditing
- [ ] Additional sanitization modes (e.g., HTML escaping if widgets support rich text)

## References

- ANSI Escape Codes: https://en.wikipedia.org/wiki/ANSI_escape_code
- Unicode Security: https://unicode.org/reports/tr36/
- Terminal Injection: https://owasp.org/www-community/attacks/Command_Injection
