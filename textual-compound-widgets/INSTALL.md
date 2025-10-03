# Installation and Usage Guide

## Quick Installation

```bash
# Install from source (for now)
cd textual-compound-widgets
pip install .

# For development
pip install -e .

# With development dependencies  
pip install -e ".[dev]"
```

## Package Structure After Installation

```python
textual_compound_widgets/
├── __init__.py              # Main exports
├── labeled_input.py         # LabeledInput widget
├── labeled_select.py        # LabeledSelect widget  
├── labeled_switch.py        # LabeledSwitch & LabeledGroupSwitch
├── labeled_textarea.py      # LabeledTextArea widget
├── labeled_readonly.py      # LabeledReadOnly widget
├── validation/              # Validation modules
│   ├── __init__.py         # Validation exports
│   ├── validate_email.py   # Email validation
│   ├── validate_name.py    # Name validation
│   ├── validate_age.py     # Age validation
│   ├── validate_phone.py   # Phone validation
│   ├── validate_password.py # Password validation
│   └── validate_url.py     # URL validation
└── styles/
    └── compound_widgets.tcss # Default styling
```

## Usage Examples

### Basic Import and Setup

```python
from textual.app import App
from textual_compound_widgets import LabeledInput, LabeledSelect

class MyApp(App):
    # Load the package's default styles
    CSS_PATH = "textual_compound_widgets/styles/compound_widgets.tcss"
    
    def compose(self):
        yield LabeledInput(label="Name", id="name")
        yield LabeledSelect(label="Country", options=[("US", "us")], id="country")
```

### With Validation

```python
from textual_compound_widgets import LabeledInput
from textual_compound_widgets.validation import validate_email, validate_name

class ValidatedForm(App):
    def on_mount(self):
        # Set up validation
        self.query_one("#name", LabeledInput).set_custom_validator(validate_name) 
        self.query_one("#email", LabeledInput).set_custom_validator(validate_email)
        
        # Mark as required
        self.query_one("#name", LabeledInput).set_required(True)
        self.query_one("#email", LabeledInput).set_required(True)
```

### All Widgets Example

```python
from textual.app import App, ComposeResult
from textual.containers import Vertical
from textual_compound_widgets import (
    LabeledInput, LabeledSelect, LabeledSwitch, 
    LabeledTextArea, LabeledReadOnly, LabeledGroupSwitch
)

class CompleteExample(App):
    CSS_PATH = "textual_compound_widgets/styles/compound_widgets.tcss"
    
    def compose(self) -> ComposeResult:
        with Vertical():
            # Text inputs
            yield LabeledInput(
                label="Full Name",
                placeholder="Enter name...",
                id="name"
            )
            
            # Dropdown selection
            yield LabeledSelect(
                label="Country",
                options=[
                    ("Select...", ""),
                    ("United States", "us"),
                    ("Canada", "ca"),
                ],
                id="country"
            )
            
            # Individual switch
            yield LabeledSwitch(
                label="Email Notifications",
                value=True,
                id="notifications"
            )
            
            # Grouped switches
            yield LabeledGroupSwitch(
                group_title="Privacy Settings",
                switches=[
                    ("Data Collection", False, "data-collection"),
                    ("Analytics", True, "analytics"),
                ]
            )
            
            # Multi-line text
            yield LabeledTextArea(
                label="Comments",
                value="Enter comments...",
                id="comments"
            )
            
            # Read-only display
            yield LabeledReadOnly(
                label="Status",
                value="Active",
                id="status"
            )
```

## Building and Distribution

### Build the Package

```bash
cd textual-compound-widgets

# Install build tools
pip install build

# Build the package
python -m build

# This creates:
# dist/textual-compound-widgets-1.0.0.tar.gz
# dist/textual_compound_widgets-1.0.0-py3-none-any.whl
```

### Install from Built Package

```bash
# Install from wheel
pip install dist/textual_compound_widgets-1.0.0-py3-none-any.whl

# Install from source distribution
pip install dist/textual-compound-widgets-1.0.0.tar.gz
```

### Publishing to PyPI (Future)

```bash
# Install twine
pip install twine

# Upload to TestPyPI first
twine upload --repository testpypi dist/*

# Upload to PyPI
twine upload dist/*
```

## Integration Tips

### Custom Styling

If you want to customize the default styles, copy the TCSS file and modify:

```bash
# Copy default styles to your project
cp "$(python -c "import textual_compound_widgets; print(textual_compound_widgets.__path__[0])")/styles/compound_widgets.tcss" ./my_custom_styles.tcss

# Then modify my_custom_styles.tcss and use in your app
```

### Validation Integration

```python
from textual_compound_widgets.validation import (
    validate_email, validate_name, validate_age
)

def setup_form_validation(app):
    """Helper function to set up common form validation"""
    
    # Name field
    name_field = app.query_one("#name", LabeledInput)
    name_field.set_custom_validator(validate_name)
    name_field.set_required(True)
    
    # Email field
    email_field = app.query_one("#email", LabeledInput) 
    email_field.set_custom_validator(validate_email)
    email_field.set_required(True)
    
    # Age field (13-120 years, COPPA compliant)
    from textual_compound_widgets.validation.validate_age import validate_service_age
    age_field = app.query_one("#age", LabeledInput)
    age_field.set_custom_validator(validate_service_age)
```

## Troubleshooting

### Import Issues

If you get import errors, ensure the package is properly installed:

```bash
pip show textual-compound-widgets

# If not found, reinstall:
pip install .
```

### Style Issues

If widgets don't look correct, ensure you're loading the CSS:

```python
class MyApp(App):
    # This is required for proper styling
    CSS_PATH = "textual_compound_widgets/styles/compound_widgets.tcss"
```

### Validation Issues

If validation isn't working, check that you've set up the validators:

```python
# Make sure to call set_custom_validator
field = self.query_one("#email", LabeledInput)
field.set_custom_validator(validate_email)  # This is required
field.set_required(True)  # This is optional
```

## Advanced Usage

### Custom Validators

Create your own validators following the same pattern:

```python
def validate_custom(value: str) -> tuple[bool, str]:
    """Custom validator example"""
    if not value:
        return False, "Value is required"
    
    if len(value) < 5:
        return False, "Must be at least 5 characters"
        
    return True, ""

# Use in your app
my_field.set_custom_validator(validate_custom)
```

### Event Handling

```python
from textual import on
from textual_compound_widgets import LabeledInput

class MyApp(App):
    @on(LabeledInput.Changed)
    def handle_input_change(self, event: LabeledInput.Changed):
        print(f"Field {event.input.id} changed to: {event.value}")
        
    @on(LabeledInput.Submitted) 
    def handle_input_submit(self, event: LabeledInput.Submitted):
        print(f"Field {event.input.id} submitted with: {event.value}")
```

## Package Contents

After installation, the package provides:

**Widgets:**
- `LabeledInput` - Text input with embedded label
- `LabeledSelect` - Dropdown with embedded label  
- `LabeledSwitch` - Individual toggle switch
- `LabeledGroupSwitch` - Multiple switches in group
- `LabeledTextArea` - Multi-line text input
- `LabeledReadOnly` - Read-only display field

**Validation Functions:**
- `validate_email` - Email format validation
- `validate_name` - Name validation (2-100 chars, letters/spaces/hyphens)
- `validate_age` - Age validation with service compliance (13-120 years)
- `validate_phone` - Phone number validation (US/International)
- `validate_password` - Password strength validation
- `validate_url` - URL format and protocol validation

**Styles:**
- `compound_widgets.tcss` - Professional blue/white theme with validation states

## Version History

**v1.0.0** - Initial release
- 5 compound widgets with embedded labels
- 6 validation modules
- Professional styling system
- Real-time validation with visual feedback
- Comprehensive documentation and examples
