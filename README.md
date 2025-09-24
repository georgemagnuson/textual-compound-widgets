# Textual Learning - Phase 2: Compound Widgets

**Created:** 2025-09-24  
**Author:** George Magnuson  
**Framework:** Textual (Python TUI Framework)

A comprehensive library of reusable compound widgets for Textual applications, featuring embedded label design, modular validation system, and professional styling.

## 🎯 Project Overview

This project demonstrates advanced Textual widget development with:

- **5 Compound Widgets** with consistent embedded label design
- **Modular Validation System** with 6 specialized validators  
- **Professional Styling** with unified TCSS theming
- **3 Demo Applications** showcasing different use cases
- **Real-time Validation** with visual feedback states

## 📁 Project Structure

```
phase2-compound-widgets/
├── components/                 # Compound widget library
│   ├── labeled_input.py       # Text input with embedded label
│   ├── labeled_select.py      # Dropdown with embedded label  
│   ├── labeled_switch.py      # Switch widgets (individual + grouped)
│   ├── labeled_textarea.py    # Multi-line text with embedded label
│   ├── labeled_readonly.py    # Read-only display with embedded label
│   └── __init__.py           # Module exports
├── validation/                # Modular validation system
│   ├── validate_email.py     # Email format validation
│   ├── validate_name.py      # Name format and length validation
│   ├── validate_age.py       # Age range validation (COPPA compliant)
│   ├── validate_phone.py     # Phone number validation
│   ├── validate_password.py  # Password strength validation
│   ├── validate_url.py       # URL format validation
│   └── __init__.py           # Validation exports
├── 01-labeled-input-demo.py   # Basic input widget demo
├── 02-mixed-form-demo.py      # Multi-widget form demo
├── 03-complete-widget-demo.py # Comprehensive widget showcase
├── compound_widgets.tcss      # Unified styling system
└── validation_example.py      # Validation usage examples
```

## 🎨 Widget Library

### Core Compound Widgets

| Widget | Purpose | Key Features |
|--------|---------|--------------|
| **LabeledInput** | Text input fields | Border title label, validation states, placeholder support |
| **LabeledSelect** | Dropdown selection | Embedded prompt, custom options, required field support |
| **LabeledSwitch** | Boolean toggles | Individual switches with border titles |
| **LabeledGroupSwitch** | Multiple switches | Grouped layout, switch-left/label-right design |
| **LabeledTextArea** | Multi-line text | Auto-expanding height, embedded label |
| **LabeledReadOnly** | Display fields | Auto-expanding for multi-line content |

### Design Philosophy

✅ **Consistent Embedded Labels** - Labels integrated into widget borders  
✅ **Visual Validation States** - Blue (neutral), Red (invalid), Green (valid)  
✅ **Professional Styling** - Modern blue/white theme with orange accents  
✅ **Responsive Layout** - Auto-sizing and flexible dimensions  
✅ **Unified CSS System** - Centralized styling in `compound_widgets.tcss`  

## 🔍 Validation System

### Modular Validators

The validation system provides specialized validators for common form fields:

- **Email:** Format, domain, length validation (5-254 chars)
- **Name:** Length (2-100 chars), character validation, format rules
- **Age:** Numeric validation, COPPA compliance (13-120 years)
- **Phone:** US/International formats, digit validation
- **Password:** Strength scoring, complexity requirements
- **URL:** Protocol validation, domain checking, HTTPS support

### Usage Example

```python
from validation import validate_email, validate_name, validate_age

# Validator functions return (is_valid, error_message) tuples
is_valid, error = validate_email("user@example.com")
if not is_valid:
    print(f"Email error: {error}")
```

## 🚀 Demo Applications

### 1. Basic Input Demo (`01-labeled-input-demo.py`)
- Focuses on LabeledInput widget
- Demonstrates validation states
- Shows placeholder and validation behavior

### 2. Mixed Form Demo (`02-mixed-form-demo.py`)
- Multiple widget types working together
- Real-time validation with custom validators
- Form submission and clearing functionality

### 3. Complete Widget Demo (`03-complete-widget-demo.py`)
- **📋 Featured Demo** - Showcases all 5 compound widgets
- Fixed instruction panel (always visible)
- Modular validation integration
- Comprehensive form workflow

## 🎮 Getting Started

### Prerequisites

```bash
pip install textual
```

### Running the Demos

```bash
# Basic input demonstration
python 01-labeled-input-demo.py

# Multi-widget form (robust validation)
python 02-mixed-form-demo.py

# Complete widget showcase (recommended)
python 03-complete-widget-demo.py
```

### Keyboard Shortcuts

- **Tab/Shift+Tab:** Navigate between fields
- **Ctrl+S:** Save form data
- **Ctrl+R:** Reset form to defaults
- **Ctrl+V:** Validate all fields
- **Escape:** Quit application

## 💻 Development Features

### CSS Architecture
- **Centralized Styling:** All widgets styled in `compound_widgets.tcss`
- **Responsive Design:** Auto-sizing containers and fields
- **Professional Theme:** Blue primary with orange section headers
- **Validation Colors:** Visual feedback for field states

### Widget Integration
```python
from components import LabeledInput, LabeledSelect, LabeledSwitch

# Create widgets with embedded labels
name_input = LabeledInput(
    label="Full Name",
    placeholder="Enter your name...",
    id="name"
)

# Apply validation
from validation import validate_name
name_input.set_custom_validator(validate_name)
name_input.set_required(True)
```

## 🏗️ Architecture Highlights

### Embedded Label Design
- Labels integrated into widget borders (not separate elements)
- Consistent visual hierarchy across all widgets
- Space-efficient layout compared to traditional label/field pairs

### Modular Validation
- Each validation type in separate module
- Easy to update validation rules in one place
- Consistent API across all validators
- Reusable across multiple projects

### Professional Styling
- Modern blue/white color scheme
- Orange section headers for visual hierarchy
- Responsive auto-sizing components
- Dark theme compatible

## 📈 Key Improvements Over Basic Widgets

1. **Visual Integration:** Labels are part of the widget, not separate
2. **Validation Feedback:** Real-time visual states with color coding
3. **Professional Appearance:** Consistent styling and spacing
4. **Better UX:** Clear instructions, keyboard shortcuts, status feedback
5. **Modular Design:** Reusable components and validation system

## 🎯 Future Enhancements

- Additional validator modules (credit card, social security, etc.)
- Custom theme support with color variations
- Advanced layout containers for complex forms
- Integration with popular Python web frameworks
- Widget testing framework

## 📝 Contributing

This project demonstrates best practices for:
- Textual widget development
- Python form validation architecture
- Professional UI/UX design patterns
- Modular code organization

---

**Built with ❤️ using Textual - The Modern Python TUI Framework**
