# Textual Compound Widgets - Installation Guide

A collection of 17+ reusable compound widgets for Textual TUI applications with built-in validation and automatic sanitization.

## Features

- ✅ **17 Ready-to-Use Widgets**: Input, selection, display, and toggle widgets
- ✅ **Automatic Sanitization**: Defense-in-depth security via `get_value()` method
- ✅ **Built-in Validation**: Specialized widgets with domain-specific validation
- ✅ **Professional Styling**: Consistent blue/green/red validation theme with embedded labels
- ✅ **Easy Integration**: Drop-in components for Textual applications

## Installation

### Option 1: Install from Local Directory (Development)

```bash
# Clone or navigate to the project directory
cd /path/to/textual-learning/phase2-compound-widgets

# Install in editable mode
pip install -e .
```

### Option 2: Install from Directory (Production)

```bash
# Install directly from the directory
pip install /path/to/textual-learning/phase2-compound-widgets
```

### Option 3: Build and Install Wheel

```bash
# Build the package
cd /path/to/textual-learning/phase2-compound-widgets
python -m build

# Install the wheel
pip install dist/textual_compound_widgets-0.1.0-py3-none-any.whl
```

## Quick Start

### 1. Import Widgets

```python
from textual.app import App, ComposeResult
from textual.containers import Container

from components import (
    LabeledInput,
    LabeledEmail,
    LabeledPassword,
    LabeledSelect,
    LabeledCheckBoxInline,
    LabeledTextArea,
)
```

### 2. Add CSS Stylesheet

```python
class MyApp(App):
    # Import the CSS from the components package
    CSS_PATH = "components/compound_widgets.tcss"

    # Or copy it to your project and reference it locally
    # CSS_PATH = "my_styles.tcss"
```

### 3. Use Widgets in Your Compose

```python
def compose(self) -> ComposeResult:
    with Container():
        yield LabeledInput(
            label="Username",
            placeholder="Enter username",
            required=True,
            id="username"
        )

        yield LabeledEmail(
            label="Email Address",
            placeholder="user@example.com",
            required=True,
            id="email"
        )

        yield LabeledPassword(
            label="Password",
            placeholder="Enter password",
            required=True,
            min_strength=2,
            id="password"
        )

        yield LabeledCheckBoxInline(
            label="I accept the Terms & Conditions",
            value=False,
            required=True,
            id="terms"
        )
```

### 4. Get Sanitized Values

```python
def action_submit_form(self) -> None:
    # Automatically sanitized values
    username = self.query_one("#username", LabeledInput).get_value()
    email = self.query_one("#email", LabeledEmail).get_value()
    password = self.query_one("#password", LabeledPassword).get_value()
    terms_accepted = self.query_one("#terms", LabeledCheckBoxInline).get_value()

    # Use sanitized values safely
    print(f"Username: {username}")
    print(f"Email: {email}")
```

## Available Widgets

### Basic Input Widgets (8)
- **LabeledInput**: Text input with embedded label and auto-sanitization
- **LabeledSelect**: Dropdown selection with embedded label
- **LabeledTextArea**: Multi-line text input with embedded label
- **LabeledDate**: Date input with YYYY-MM-DD validation
- **LabeledSwitch**: Individual on/off switch
- **LabeledGroupSwitch**: Multiple switches in a group
- **LabeledReadOnly**: Read-only text display
- **LabeledReadOnlyArea**: Scrollable read-only text area

### Selection Widgets (2)
- **LabeledCheckBoxInline**: Compact checkbox with inline label (no outer border)
- **LabeledRadioBox**: Radio button group with exclusive selection

**Note:** LabeledCheckBoxInline is more compact than LabeledSwitch and ideal for forms with multiple boolean inputs.

### Specialized Input Widgets (6)
- **LabeledEmail**: Email input with format validation
- **LabeledPassword**: Password with show/hide toggle and strength validation
- **LabeledURL**: URL input with protocol validation
- **LabeledPhone**: Phone number with format validation
- **LabeledAge**: Age input with range validation (COPPA compliant)
- **LabeledLocalFileName**: File path input with existence checking

## Widget Features

### Automatic Sanitization

All input widgets include automatic sanitization via the `get_value()` method:

```python
# Get sanitized value (default, recommended)
clean_value = widget.get_value()

# Get raw value if needed
raw_value = widget.get_value(sanitized=False)
```

**What's sanitized:**
- ANSI escape sequences removed
- Control characters stripped
- Dangerous Unicode normalized
- HTML/script tags neutralized

### Validation

Specialized widgets include built-in validation:

```python
# Validate a field
email_widget = self.query_one("#email", LabeledEmail)
is_valid = email_widget.validate_content()

# Visual feedback automatically applied:
# - Blue border = neutral (not yet validated)
# - Red border = invalid
# - Green border = valid
```

### Custom Validators

Add custom validation to any widget:

```python
def custom_validator(value: str) -> Tuple[bool, str]:
    if len(value) < 3:
        return False, "Must be at least 3 characters"
    return True, ""

widget.set_custom_validator(custom_validator)
```

## Complete Example

```python
from textual.app import App, ComposeResult
from textual.containers import Container, Horizontal
from textual.widgets import Button, Header, Footer
from textual import on

from components import (
    LabeledInput,
    LabeledEmail,
    LabeledPassword,
    LabeledCheckBoxInline,
)


class MyFormApp(App):
    CSS_PATH = "components/compound_widgets.tcss"

    def compose(self) -> ComposeResult:
        yield Header()

        with Container():
            with Horizontal():
                yield LabeledInput(
                    label="First Name",
                    placeholder="Enter first name",
                    required=True,
                    id="first-name"
                )
                yield LabeledInput(
                    label="Last Name",
                    placeholder="Enter last name",
                    required=True,
                    id="last-name"
                )

            yield LabeledEmail(
                label="Email",
                placeholder="user@example.com",
                required=True,
                id="email"
            )

            yield LabeledPassword(
                label="Password",
                placeholder="Enter password",
                required=True,
                min_strength=2,
                id="password"
            )

            yield LabeledCheckBoxInline(
                label="I accept the terms and conditions",
                value=False,
                required=True,
                id="terms"
            )

            yield Button("Submit", id="submit-btn", variant="primary")

        yield Footer()

    @on(Button.Pressed, "#submit-btn")
    def on_submit(self) -> None:
        # Get sanitized values
        first_name = self.query_one("#first-name", LabeledInput).get_value()
        last_name = self.query_one("#last-name", LabeledInput).get_value()
        email = self.query_one("#email", LabeledEmail).get_value()
        password = self.query_one("#password", LabeledPassword).get_value()
        terms = self.query_one("#terms", LabeledCheckBoxInline).get_value()

        # Validate all fields
        if not all([
            self.query_one("#first-name").validate_content() if hasattr(self.query_one("#first-name"), "validate_content") else True,
            self.query_one("#email").validate_content(),
            self.query_one("#password").validate_content(),
            self.query_one("#terms").validate_content(),
        ]):
            self.notify("Please fix validation errors", severity="error")
            return

        # Process sanitized data
        self.notify(f"Form submitted for {first_name} {last_name}", severity="information")


if __name__ == "__main__":
    app = MyFormApp()
    app.run()
```

## Customizing Styles

You can customize the widget appearance by:

1. **Copy the CSS file** to your project:
   ```bash
   cp components/compound_widgets.tcss my_custom_widgets.tcss
   ```

2. **Modify the variables** at the top of the file:
   ```css
   /* Border Colors */
   $border-default: #60a5fa;    /* Change to your color */
   $border-focus: #60a5fa;
   $border-valid: #10b981;
   $border-invalid: #ef4444;
   ```

3. **Reference your custom CSS** in your app:
   ```python
   class MyApp(App):
       CSS_PATH = "my_custom_widgets.tcss"
   ```

## Documentation

- **Widget API**: See docstrings in each widget file
- **Sanitization Guide**: `components/SANITIZER_GUIDE.md`
- **CSS Customization**: `CUSTOM_CSS_GUIDE.md`
- **Examples**: See demo files `01-*.py` through `08-*.py`

## Requirements

- Python >= 3.10
- Textual >= 0.50.0

## License

MIT License

## Support

For issues and questions, please visit the [GitHub repository](https://github.com/georgemagnuson/textual-learning).
