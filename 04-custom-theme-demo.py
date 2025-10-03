#!/usr/bin/env python3
"""
04-custom-theme-demo.py
=======================
Generated: 2025-09-25.1910
Purpose: Demo showing how to use compound_widgets_custom.tcss with CSS variables

This demo shows the same widgets as 03-complete-widget-demo.py but uses the
customizable CSS file. To change the theme, simply edit the variables in
compound_widgets_custom.tcss.

CUSTOMIZATION EXAMPLES:
1. Change $border-readonly to magenta for magenta read-only borders
2. Change $border-default to purple for purple theme
3. Change $border-invalid to orange for orange error states
4. Change $switch-on-bg to blue for blue switches when ON

Just edit the :root section in compound_widgets_custom.tcss!
"""

from textual.app import App, ComposeResult
from textual.containers import Container, Horizontal, Vertical
from textual.widgets import Header, Footer, Static, Button
from textual.binding import Binding
from textual import on

# Import all compound widgets
from components import (
    LabeledInput, 
    LabeledSelect, 
    LabeledSwitch,
    LabeledTextArea,
    LabeledReadOnly,
    LabeledDate
)

# Import validation modules
from validation import validate_email, validate_name, validate_date
from validation.validate_age import validate_service_age
from validation.validate_date import validate_birth_date


class CustomThemeDemo(App):
    """Demo using customizable CSS with variables."""
    
    # Use the custom CSS file with variables
    CSS_PATH = "compound_widgets_custom.tcss"
    
    TITLE = "Custom Theme Demo - Edit CSS Variables!"
    SUB_TITLE = "Change colors in compound_widgets_custom.tcss"
    
    BINDINGS = [
        Binding("escape", "quit", "Quit", priority=True),
        Binding("ctrl+s", "save_form", "Save", priority=True),
        Binding("ctrl+r", "reset_form", "Reset", priority=True),
        Binding("ctrl+v", "validate_all", "Validate", priority=True),
    ]    
    
    def compose(self) -> ComposeResult:
        """Create the demo interface."""
        yield Header()
        
        # Instructions section - OUTSIDE of scrollable form area
        with Container(id="instructions-container"):
            yield Static("Customization Instructions", classes="section-header")
            yield LabeledReadOnly(
                label="How to Customize",
                value="This demo uses compound_widgets_custom.tcss with CSS variables. Open that file and change the :root variables to customize colors instantly!",
                id="custom-info"
            )
            yield LabeledReadOnly(
                label="Quick Examples",
                value="• Change $border-readonly: magenta for magenta borders • Change $border-default: purple for purple theme • Change $switch-on-bg: blue for blue switches • All changes cascade automatically!",
                id="examples"
            )
        
        with Container(id="main-container"):
            with Vertical(id="form-section"):
                
                # User input fields
                yield Static("User Information", classes="section-header")
                yield LabeledInput(
                    label="Full Name",
                    placeholder="Enter your full name...",
                    id="name"
                )
                yield LabeledInput(
                    label="Email Address", 
                    placeholder="your.email@example.com",
                    id="email"
                )
                yield LabeledInput(
                    label="Age",
                    placeholder="Enter age",
                    type="integer",
                    id="age"
                )
                yield LabeledDate(
                    label="Birth Date",
                    placeholder="YYYY-MM-DD",
                    required=True,
                    id="birthdate"
                )
                
                # Selection fields
                yield Static("Preferences", classes="section-header")
                yield LabeledSelect(
                    label="Country",
                    options=[
                        ("Select country...", ""),
                        ("United States", "us"),
                        ("Canada", "ca"),
                        ("United Kingdom", "uk"),
                        ("Australia", "au"),
                        ("New Zealand", "nz"),
                    ],
                    id="country"
                )
                
                # Switch fields
                yield Static("Notifications", classes="section-header")
                yield LabeledSwitch(
                    label="Email Notifications",
                    value=True,
                    id="email-notifications"
                )
                yield LabeledSwitch(
                    label="Marketing Updates",
                    value=False,
                    id="marketing-updates"
                )
                
                # Text area
                yield Static("Additional Info", classes="section-header")
                yield LabeledTextArea(
                    label="Description",
                    value="Enter description...",
                    required=True,
                    id="description"
                )
                
                # Read-only display
                yield Static("Status", classes="section-header")
                yield LabeledReadOnly(
                    label="Current Status",
                    value="Theme: Custom (Edit CSS to change)",
                    id="status-display"
                )
                
                # Buttons
                with Horizontal(id="button-section"):
                    yield Button("Validate All", variant="primary", id="validate-btn")
                    yield Button("Reset Form", variant="default", id="reset-btn")
        
        yield Footer()
    
    def on_mount(self) -> None:
        """Set up the form after mounting."""
        # Update status
        status_field = self.query_one("#status-display", LabeledReadOnly)
        status_field.set_value("Theme: Custom CSS with Variables")
        
        # Set up validation
        self.setup_validation()
    
    def setup_validation(self) -> None:
        """Configure validation for form fields."""
        
        # Name validation
        def name_validator(value: str):
            is_valid, error = validate_name(value)
            return is_valid, error
        
        # Email validation  
        def email_validator(value: str):
            is_valid, error = validate_email(value)
            return is_valid, error
        
        # Age validation
        def age_validator(value: str):
            is_valid, error = validate_service_age(value)
            return is_valid, error
        
        # Birth date validation
        def birthdate_validator(value: str):
            is_valid, error = validate_birth_date(value)
            return is_valid, error
        
        # Apply validators
        try:
            self.query_one("#name", LabeledInput).set_custom_validator(name_validator)
            self.query_one("#email", LabeledInput).set_custom_validator(email_validator)  
            self.query_one("#age", LabeledInput).set_custom_validator(age_validator)
            self.query_one("#birthdate", LabeledDate).set_custom_validator(birthdate_validator)
        except Exception as e:
            pass
        
        # Set required fields
        try:
            self.query_one("#name", LabeledInput).set_required(True)
            self.query_one("#email", LabeledInput).set_required(True)
            self.query_one("#age", LabeledInput).set_required(True)
            self.query_one("#birthdate", LabeledDate).set_required(True)
            self.query_one("#description", LabeledTextArea).set_required(True)
        except Exception as e:
            pass
    
    @on(Button.Pressed, "#validate-btn")
    def validate_all_fields(self) -> None:
        """Validate all form fields."""
        validation_results = []
        
        # Validate name
        name_value = self.query_one("#name", LabeledInput).value
        is_valid, error = validate_name(name_value)
        if is_valid:
            validation_results.append("✅ Name is valid")
        else:
            validation_results.append(f"❌ Name: {error}")
        
        # Validate email
        email_value = self.query_one("#email", LabeledInput).value
        is_valid, error = validate_email(email_value)
        if is_valid:
            validation_results.append("✅ Email is valid")
        else:
            validation_results.append(f"❌ Email: {error}")
        
        # Validate age
        age_value = self.query_one("#age", LabeledInput).value
        is_valid, error = validate_service_age(age_value)
        if is_valid:
            validation_results.append("✅ Age is valid")
        else:
            validation_results.append(f"❌ Age: {error}")
        
        # Validate birth date
        birthdate_value = self.query_one("#birthdate", LabeledDate).value
        is_valid, error = validate_birth_date(birthdate_value)
        if is_valid:
            validation_results.append("✅ Birth Date is valid")
        else:
            validation_results.append(f"❌ Birth Date: {error}")
        
        # Show results
        summary = "\n".join(validation_results)
        self.notify(f"Validation Results:\n{summary}", timeout=8)
        
        # Update status
        status_field = self.query_one("#status-display", LabeledReadOnly)
        valid_count = sum(1 for result in validation_results if result.startswith("✅"))
        total_count = len(validation_results)
        status_field.set_value(f"Validated: {valid_count}/{total_count} fields valid")
    
    @on(Button.Pressed, "#reset-btn")
    def reset_form(self) -> None:
        """Reset all form fields."""
        self.query_one("#name", LabeledInput).value = ""
        self.query_one("#email", LabeledInput).value = ""
        self.query_one("#age", LabeledInput).value = ""
        self.query_one("#birthdate", LabeledDate).clear()
        self.query_one("#country", LabeledSelect).value = ""
        self.query_one("#description", LabeledTextArea).set_value("")
        
        status_field = self.query_one("#status-display", LabeledReadOnly)
        status_field.set_value("Reset - Theme: Custom CSS")
        
        self.notify("Form reset - Edit CSS to change theme!", severity="information")
    
    def action_save_form(self) -> None:
        """Save form (Ctrl+S)."""
        self.notify("Form saved! (Demo only)", severity="information")
    
    def action_reset_form(self) -> None:
        """Reset form (Ctrl+R)."""
        self.reset_form()
    
    def action_validate_all(self) -> None:
        """Validate all (Ctrl+V)."""
        self.validate_all_fields()


if __name__ == "__main__":
    app = CustomThemeDemo()
    app.run()
