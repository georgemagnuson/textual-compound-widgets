#!/usr/bin/env python3
"""
03-complete-widget-demo.py
==========================
Generated: 2025-09-23.1758
Updated: 2025-09-23.1825 - Reorganized sections, Metadata moved to bottom
Purpose: Comprehensive demo showcasing all 5 compound widgets

This demo showcases the complete textual-learning compound widget library:
- LabeledInput (with validation bug demonstration)
- LabeledSelect (dropdown selection)
- LabeledSwitch (boolean toggle)
- LabeledTextArea (multi-line text input) - NEW
- LabeledReadOnly (display-only fields) - NEW

All widgets demonstrate the embedded label design with consistent styling.
Perfect for testing the complete widget set before migrating to second_brain.

FEATURES DEMONSTRATED:
- Embedded label design using border_title
- Validation states (neutral blue, valid green, invalid red)
- Focus management and form navigation
- Complete form workflow with all widget types
- Read-only field display for metadata (moved to bottom)
- Multi-line content editing

VALIDATION BUG DEMONSTRATION:
- Text fields (name, email) show incorrect validation with placeholder text
- Integer field (age) shows correct validation behavior
- This difference will be investigated and fixed after testing
"""

from textual.app import App, ComposeResult
from textual.containers import Container, Vertical, Horizontal
from textual.widgets import Header, Footer, Button, Static
from textual import on
from textual.binding import Binding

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


class CompleteWidgetDemo(App):
    """Comprehensive demo of all compound widgets with embedded labels."""
    
    CSS_PATH = "compound_widgets.tcss"
    TITLE = "Complete Widget Demo - Textual Learning"
    SUB_TITLE = "All 5 Compound Widgets with Embedded Label Design"
    
    BINDINGS = [
        Binding("escape", "quit", "-Quit ", priority=True),
        Binding("ctrl+s", "save_form", "ave ", priority=True),
        Binding("ctrl+r", "reset_form", "eset ", priority=True),
        Binding("ctrl+v", "validate_all", "alidate ", priority=True),
    ]    
    def compose(self) -> ComposeResult:
        """Create the demo interface with all widget types."""
        yield Header()
        
        # Instructions section - OUTSIDE of scrollable form area
        with Container(id="instructions-container"):
            yield Static("Instructions", classes="section-header")
            yield LabeledReadOnly(
                label="Demo Purpose",
                value="This demo showcases all 5 compound widgets: LabeledInput, LabeledSelect, LabeledSwitch, LabeledTextArea, and LabeledReadOnly. Each widget uses embedded label design with consistent styling.",
                id="demo-purpose"
            )
            yield LabeledReadOnly(
                label="How to Use",
                value="• Fill out all form fields to test validation • Use TAB to navigate between fields • Press Ctrl+S to save form data • Press Ctrl+R to reset form • Press Validate button to check all fields",
                id="instructions"
            )
            yield LabeledReadOnly(
                label="Validation Features",
                value="Enhanced validation with modular system: Name (2+ chars, letters only), Email (@ and . required), Age (13-120 years). Real-time validation as you type, plus manual validation button. Colors: Blue (neutral), Red (invalid), Green (valid).",
                id="validation-info"
            )

        with Container(id="main-container"):
            with Vertical(id="form-section"):
                
                # Section 1: User input fields (NOW AT TOP)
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
                
                # Section 2: Selection fields
                yield Static("Preferences", classes="section-header")
                yield LabeledSelect(
                    label="Country",
                    options=[
                        ("Select your country...", ""),
                        ("United States", "us"),
                        ("Canada", "ca"),
                        ("United Kingdom", "uk"),
                        ("New Zealand", "nz"),
                        ("Australia", "au"),
                        ("Germany", "de"),
                    ],
                    id="country"
                )
                yield LabeledSelect(
                    label="Experience Level",
                    options=[
                        ("Select your level...", ""),
                        ("Beginner", "beginner"),
                        ("Intermediate", "intermediate"),
                        ("Advanced", "advanced"),
                        ("Expert", "expert"),
                    ],
                    id="experience"
                )
                
                # Section 3: Boolean preferences
                yield Static("Settings", classes="section-header")
                with Horizontal():  # Place switches side by side
                    yield LabeledSwitch(
                        label="Email Notifications:",
                        value=True,
                        id="email-notifications"
                    )
                    yield LabeledSwitch(
                        label="Marketing Updates:",
                        value=False,
                        id="marketing-updates"
                    )
                
                # Section 4: Multi-line content (NEW WIDGET)
                yield Static("Content", classes="section-header")
                yield LabeledTextArea(
                    label="Description",
                    value="Enter a detailed description of your project or goals...\n\nThis text area supports multiple lines and will scroll when content exceeds the display area.",
                    required=True,
                    id="description"
                )
                yield LabeledTextArea(
                    label="Notes",
                    value="",
                    required=False,
                    id="notes"
                )                
                # Section 5: Read-only metadata fields (MOVED TO BOTTOM)
                yield Static("Metadata (Read-Only Fields)", classes="section-header")
                yield LabeledReadOnly(
                    label="Record ID",
                    value="REC-2025-09-23-001",
                    id="record-id"
                )
                yield LabeledReadOnly(
                    label="Created",
                    value="2025-09-23 17:58:27",
                    id="created-timestamp"
                )
                yield LabeledReadOnly(
                    label="Status",
                    value="Ready for Input",
                    id="status-display"
                )
            
            # Action buttons - docked to bottom
            with Horizontal(id="button-section"):
                yield Button("Save Profile", variant="primary", id="save-btn")
                yield Button("Reset Form", variant="default", id="reset-btn") 
                yield Button("Validate All", variant="default", id="validate-btn")
                yield Button("Clear Form", variant="default", id="clear-btn")
        
        yield Footer()
    
    def on_mount(self) -> None:
        """Set up the form after mounting."""
        # Update one of the readonly fields to show dynamic behavior
        status_field = self.query_one("#status-display", LabeledReadOnly)
        status_field.set_value("Ready for Input")
        
        # Set up validation for form fields
        self.setup_validation()
    
    def setup_validation(self) -> None:
        """Configure validation for all form fields using modular validators."""
        
        # Name validation - using the modular validator
        def name_validator(value: str):
            is_valid, error = validate_name(value)
            return is_valid, error
        
        # Email validation - using the modular validator  
        def email_validator(value: str):
            is_valid, error = validate_email(value)
            return is_valid, error
        
        # Age validation - using service age validator (13-120)
        def age_validator(value: str):
            is_valid, error = validate_service_age(value)
            return is_valid, error
        
        # Birth date validation
        def birthdate_validator(value: str):
            is_valid, error = validate_birth_date(value)
            return is_valid, error
        
        # Apply validators to input fields
        try:
            self.query_one("#name", LabeledInput).set_custom_validator(name_validator)
            self.query_one("#email", LabeledInput).set_custom_validator(email_validator)  
            self.query_one("#age", LabeledInput).set_custom_validator(age_validator)
            self.query_one("#birthdate", LabeledDate).set_custom_validator(birthdate_validator)
        except Exception as e:
            # Handle case where widgets aren't found yet
            pass
        
        # Set required status for fields
        try:
            self.query_one("#name", LabeledInput).set_required(True)
            self.query_one("#email", LabeledInput).set_required(True)
            self.query_one("#age", LabeledInput).set_required(True)
            self.query_one("#birthdate", LabeledDate).set_required(True)
            self.query_one("#country", LabeledSelect).set_required(True)
            self.query_one("#experience", LabeledSelect).set_required(True)
            self.query_one("#description", LabeledTextArea).set_required(True)
        except Exception as e:
            # Handle case where widgets aren't found yet
            pass    
    @on(Button.Pressed, "#save-btn")
    def save_form(self) -> None:
        """Handle save button press."""
        self.notify("Form saved! (Demo only - not actually saved)", severity="information")
        
        # Update status field to show interaction
        status_field = self.query_one("#status-display", LabeledReadOnly)
        status_field.set_value("Saved")
    
    @on(Button.Pressed, "#reset-btn") 
    def reset_form(self) -> None:
        """Reset all form fields to defaults."""
        # Reset input fields
        self.query_one("#name", LabeledInput).value = ""
        self.query_one("#email", LabeledInput).value = ""
        self.query_one("#age", LabeledInput).value = ""
        self.query_one("#birthdate", LabeledDate).clear()
        
        # Reset selects  
        self.query_one("#country", LabeledSelect).value = ""
        self.query_one("#experience", LabeledSelect).value = ""
        
        # Reset switches
        self.query_one("#email-notifications", LabeledSwitch).value = True
        self.query_one("#marketing-updates", LabeledSwitch).value = False
        
        # Reset text areas
        self.query_one("#description", LabeledTextArea).set_value("")
        self.query_one("#notes", LabeledTextArea).set_value("")
        
        # Update status
        status_field = self.query_one("#status-display", LabeledReadOnly)
        status_field.set_value("Reset")
        
        self.notify("Form reset to defaults", severity="information")    
    @on(Button.Pressed, "#validate-btn")
    def validate_all_fields(self) -> None:
        """Manually validate all form fields using modular validators."""
        validation_results = []
        
        # Validate name field using modular validator
        name_value = self.query_one("#name", LabeledInput).value
        is_valid, error = validate_name(name_value)
        if is_valid:
            validation_results.append("✅ Name is valid")
        else:
            validation_results.append(f"❌ Name: {error}")
            
        # Validate email field using modular validator
        email_value = self.query_one("#email", LabeledInput).value
        is_valid, error = validate_email(email_value)
        if is_valid:
            validation_results.append("✅ Email is valid")
        else:
            validation_results.append(f"❌ Email: {error}")
            
        # Validate age field using modular validator
        age_value = self.query_one("#age", LabeledInput).value
        is_valid, error = validate_service_age(age_value)
        if is_valid:
            validation_results.append("✅ Age is valid")
        else:
            validation_results.append(f"❌ Age: {error}")
        
        # Validate birth date field using modular validator
        birthdate_value = self.query_one("#birthdate", LabeledDate).value
        is_valid, error = validate_birth_date(birthdate_value)
        if is_valid:
            validation_results.append("✅ Birth Date is valid")
        else:
            validation_results.append(f"❌ Birth Date: {error}")
        
        # Validate required selects (basic validation)
        country_value = self.query_one("#country", LabeledSelect).value
        if not country_value:
            validation_results.append("❌ Country is required")
        else:
            validation_results.append("✅ Country is valid")
            
        experience_value = self.query_one("#experience", LabeledSelect).value
        if not experience_value:
            validation_results.append("❌ Experience level is required")
        else:
            validation_results.append("✅ Experience level is valid")
        
        # Validate required text area (basic validation)
        description_widget = self.query_one("#description", LabeledTextArea)
        try:
            if not description_widget.validate_content():
                validation_results.append("❌ Description is required")
            else:
                validation_results.append("✅ Description is valid")
        except:
            # Fallback if validate_content method doesn't exist
            desc_value = description_widget.value if hasattr(description_widget, 'value') else ""
            if not desc_value.strip():
                validation_results.append("❌ Description is required")
            else:
                validation_results.append("✅ Description is valid")
        
        # Show validation summary
        summary = "\n".join(validation_results)
        self.notify(f"Validation Results:\n{summary}", timeout=8)
        
        # Update status field to show validation was run
        status_field = self.query_one("#status-display", LabeledReadOnly)
        valid_count = sum(1 for result in validation_results if result.startswith("✅"))
        total_count = len(validation_results)
        status_field.set_value(f"Validated: {valid_count}/{total_count} fields valid")    
    @on(Button.Pressed, "#clear-btn")
    def clear_form(self) -> None:
        """Clear all form fields."""
        # Clear all input fields
        self.query_one("#name", LabeledInput).value = ""
        self.query_one("#email", LabeledInput).value = ""
        self.query_one("#age", LabeledInput).value = ""
        self.query_one("#birthdate", LabeledDate).clear()
        
        # Clear selects
        self.query_one("#country", LabeledSelect).value = ""
        self.query_one("#experience", LabeledSelect).value = ""
        
        # Clear text areas
        self.query_one("#description", LabeledTextArea).set_value("")
        self.query_one("#notes", LabeledTextArea).set_value("")
        
        # Switches keep their current values (user preference)
        
        # Update status
        status_field = self.query_one("#status-display", LabeledReadOnly)
        status_field.set_value("Cleared")
        
        self.notify("Form cleared", severity="information")
    
    # Keyboard action handlers
    def action_save_form(self) -> None:
        """Save form via keyboard shortcut."""
        self.save_form()
    
    def action_reset_form(self) -> None:
        """Reset form via keyboard shortcut."""
        self.reset_form()
    
    def action_validate_all(self) -> None:
        """Validate all fields via keyboard shortcut."""
        self.validate_all_fields()
    
    # Widget change handlers for demonstration
    @on(LabeledInput.Changed)
    def on_input_changed(self, event: LabeledInput.Changed) -> None:
        """Handle input field changes."""
        # Update status to show activity
        status_field = self.query_one("#status-display", LabeledReadOnly)
        status_field.set_value("Editing...")
    
    @on(LabeledTextArea.Changed)
    def on_textarea_changed(self, event: LabeledTextArea.Changed) -> None:
        """Handle textarea changes."""
        # Update status to show activity
        status_field = self.query_one("#status-display", LabeledReadOnly)
        status_field.set_value("Editing Content...")


if __name__ == "__main__":
    app = CompleteWidgetDemo()
    app.run()
