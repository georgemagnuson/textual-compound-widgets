#!/usr/bin/env python3
"""
02-mixed-form-demo.py
=====================
Generated: 2025-09-16.0027
Updated: 2025-09-17.1359
Purpose: Demonstrate LabeledInput and LabeledSelect working together

RECENT CHANGES:
- Extracted all CSS to external mixed_form_demo.tcss file
- Removed conflicting ID-specific styling for #country and #gender
- Fixed LabeledSelect display consistency issues
- Added LabeledSwitch compound widget for email notifications with vertical centering
- FIXED: LabeledInput validation logic with user interaction tracking
- Updated clear form to use new clear_and_reset() method

VALIDATION IMPROVEMENTS:
- Blue border: Neutral state (field not yet interacted with)
- Red border: Invalid state (user interacted but field empty/invalid)
- Green border: Valid state (user entered valid content)
- Proper placeholder text detection preventing false positive validation

LEARNING OBJECTIVES:
- Use multiple labeled component types in one form
- See consistent styling across different widget types
- Understand form composition with mixed input types
- Learn validation patterns for different field types

KEY CONCEPTS:
- LabeledInput and LabeledSelect: Consistent component family
- Mixed form validation and feedback
- Professional form layouts with varied field types
- Component composition and reusability

WHAT THIS DEMONSTRATES:
- Multiple component types with unified styling
- Real-world form patterns with different input types
- Validation across different widget types
- Professional form design with labeled borders

NEXT STEPS:
- 03-form-container.py: Create a FormContainer widget
- 04-advanced-validation.py: Complex validation patterns
"""

import sys
import os

# Add the parent directory to the path so we can import components
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from textual.app import App, ComposeResult
from textual.containers import Horizontal, Vertical
from textual.widgets import Button, Header, Footer, Static
from textual import on

from components import LabeledInput, LabeledSelect, LabeledSwitch, LabeledGroupSwitch


class MixedFormDemo(App):
    """Demonstrate LabeledInput and LabeledSelect working together."""
    
    TITLE = "Mixed Form Demo - Textual Learning"
    
    # Use external TCSS file for styling
    CSS_PATH = "compound_widgets.tcss"
    
    def compose(self) -> ComposeResult:
        """Define the UI structure using both LabeledInput and LabeledSelect widgets."""
        yield Header()
        
        # Main form container
        with Vertical(id="main-container"):
            # Form section with all custom labeled components
            with Vertical(id="form-section"):
                # Text inputs using LabeledInput
                yield LabeledInput(
                    label="Full Name",
                    placeholder="Enter your full name...",
                    id="full-name"
                )
                
                yield LabeledInput(
                    label="Email Address", 
                    placeholder="your.email@example.com",
                    id="email"
                )
                
                # Country selection using LabeledSelect
                yield LabeledSelect(
                    label="Country",
                    options=[
                        ("United States", "US"),
                        ("Canada", "CA"), 
                        ("United Kingdom", "UK"),
                        ("Australia", "AU"),
                        ("Germany", "DE"),
                        ("France", "FR"),
                        ("Japan", "JP"),
                        ("Other", "OTHER")
                    ],
                    prompt="Select your country...",
                    id="country"
                )
                
                # Gender selection using LabeledSelect instead of RadioSet
                yield LabeledSelect(
                    label="Gender",
                    options=[
                        ("Male", "male"),
                        ("Female", "female"),
                        ("Other", "other"),
                        ("Prefer not to say", "private")
                    ],
                    prompt="Select gender...",
                    id="gender"
                )
                
                # Experience level using LabeledSelect
                yield LabeledSelect(
                    label="Experience Level",
                    options=[
                        ("Beginner", "beginner"),
                        ("Intermediate", "intermediate"),
                        ("Advanced", "advanced"),
                        ("Expert", "expert")
                    ],
                    prompt="Select your level...",
                    id="experience"
                )
                
                # Age input using LabeledInput
                yield LabeledInput(
                    label="Age",
                    placeholder="25",
                    type="integer",
                    id="age"
                )
                
                # Preferred language using LabeledSelect
                yield LabeledSelect(
                    label="Preferred Language",
                    options=[
                        ("English", "en"),
                        ("Spanish", "es"),
                        ("French", "fr"), 
                        ("German", "de"),
                        ("Chinese", "zh"),
                        ("Japanese", "ja")
                    ],
                    prompt="Select language...",
                    id="language"
                )
                
                # Individual switch example
                yield LabeledSwitch(
                    label="Dark Mode",
                    value=False,
                    id="dark-mode"
                )
                
                # Grouped switches example
                yield LabeledGroupSwitch(
                    group_title="Notification Settings",
                    switches=[
                        ("Email Notifications", True, "email-notifications"),
                        ("Marketing Updates", False, "marketing-updates"),
                        ("Security Alerts", True, "security-alerts"),
                    ]
                )
            
            # Button section - now positioned after Experience Level
            with Horizontal(id="button-section"):
                yield Button("Submit Profile", id="submit-btn", classes="-primary")
                yield Button("Clear Form", id="clear-btn", classes="-secondary")
                yield Button("Validate Fields", id="validate-btn", classes="-secondary")
            
            # Output section for form submission results
#             with Vertical(id="output-section"):
#                yield Static("", id="output")
        
        yield Footer()
    
    def on_mount(self) -> None:
        """Set up the form container styling after mounting."""
        main_container = self.query_one("#main-container", Vertical)
        main_container.border_title = "Mixed Form Demo - User Profile Form"
        main_container.border_subtitle = "Complete all fields to continue"
        main_container.styles.border_title_align = "center"
        
        # Add border title to the email notifications switch
        email_notifications = self.query_one("#email-notifications", LabeledSwitch)
        email_notifications.set_border_style("Preferences")
        
        # Mark all form fields as required for blur validation
        self.query_one("#full-name", LabeledInput).set_required(True)
        self.query_one("#email", LabeledInput).set_required(True)
        self.query_one("#age", LabeledInput).set_required(True)
        self.query_one("#country", LabeledSelect).set_required(True)
        self.query_one("#gender", LabeledSelect).set_required(True)
        self.query_one("#experience", LabeledSelect).set_required(True)
        self.query_one("#language", LabeledSelect).set_required(True)
        
        # Set up unified validation rules that match Submit button logic
        def validate_name(value: str) -> tuple[bool, str]:
            if len(value) < 2:
                return False, "Name too short"
            return True, ""
        
        def validate_email(value: str) -> tuple[bool, str]:
            if "@" not in value or "." not in value:
                return False, "Invalid email format"
            return True, ""
        
        def validate_age(value: str) -> tuple[bool, str]:
            try:
                age_int = int(value)
                if age_int < 13 or age_int > 120:
                    return False, "Age must be 13-120"
                return True, ""
            except ValueError:
                return False, "Age must be a number"
        
        # Apply unified validation rules to all fields
        self.query_one("#full-name", LabeledInput).set_custom_validator(validate_name)
        self.query_one("#email", LabeledInput).set_custom_validator(validate_email)
        self.query_one("#age", LabeledInput).set_custom_validator(validate_age)
    
    @on(Button.Pressed, "#submit-btn")
    def submit_form(self, event: Button.Pressed) -> None:
        """Handle form submission with comprehensive validation."""
        # Get all form fields - now all using custom components
        full_name = self.query_one("#full-name", LabeledInput)
        email = self.query_one("#email", LabeledInput)
        country = self.query_one("#country", LabeledSelect)
        gender = self.query_one("#gender", LabeledSelect)
        experience = self.query_one("#experience", LabeledSelect)
        age = self.query_one("#age", LabeledInput)
        language = self.query_one("#language", LabeledSelect)
        email_notifications = self.query_one("#email-notifications", LabeledSwitch)
        output = self.query_one("#output", Static)
        
        # Clear previous status messages for labeled components
        for field in [full_name, email, country, gender, experience, age, language]:
            field.clear_status()
        
        # Validation using unified validation system - same as individual fields
        is_valid = True
        
        # All input fields now use the same validation rules as blur/validate buttons
        if not full_name.force_validate():
            is_valid = False
            
        if not email.force_validate():
            is_valid = False
        
        if not age.force_validate():
            is_valid = False
        
        # Select validation - now all using LabeledSelect
        if not country.is_valid_selection():
            country.set_error_message("Please select your country")
            is_valid = False
            
        if not gender.is_valid_selection():
            gender.set_error_message("Please select gender")
            is_valid = False
            
        if not experience.is_valid_selection():
            experience.set_error_message("Please select experience level")
            is_valid = False
            
        if not language.is_valid_selection():
            language.set_error_message("Please select preferred language")
            is_valid = False
        
        if is_valid:
            # Show success messages
            full_name.set_success_message("Valid")
            email.set_success_message("Valid") 
            country.set_success_message("Valid")
            experience.set_success_message("Valid")
            age.set_success_message("Valid")
            language.set_success_message("Valid")
            
            # Display form data
            output.update(
                f"Profile Submitted Successfully!\n\n"
                f"Name: {full_name.value}\n"
                f"Email: {email.value}\n"
                f"Country: {country.value}\n"
                f"Experience: {experience.value}\n"
                f"Age: {age.value}\n"
                f"Language: {language.value}"
            )
        else:
            output.update("Please fix the validation errors above and try again.")
    
    @on(Button.Pressed, "#clear-btn")
    def clear_form(self, event: Button.Pressed) -> None:
        """Clear all form fields and status messages - reset to blue neutral state."""
        # Clear inputs using new interaction-aware method
        inputs = self.query(LabeledInput)
        for input_widget in inputs:
            input_widget.clear_and_reset()  # This clears value AND resets interaction state
        
        # Clear all labeled selects
        labeled_selects = self.query(LabeledSelect)
        for select_widget in labeled_selects:
            select_widget.clear()
            select_widget.clear_status()
        
        # Reset switch to default value
        email_notifications = self.query_one("#email-notifications", LabeledSwitch)
        email_notifications.value = True
            
        # Clear any output messages
        output = self.query_one("#output", Static)
        output.update("")
        
        # Focus the first field
        self.query_one("#full-name", LabeledInput).focus()
    
    @on(Button.Pressed, "#validate-btn") 
    def test_validation(self, event: Button.Pressed) -> None:
        """Validate all fields using the force_validate method (Validate Fields button)."""
        # Get all form fields
        full_name = self.query_one("#full-name", LabeledInput)
        email = self.query_one("#email", LabeledInput)
        country = self.query_one("#country", LabeledSelect)
        gender = self.query_one("#gender", LabeledSelect)
        experience = self.query_one("#experience", LabeledSelect)
        age = self.query_one("#age", LabeledInput)
        language = self.query_one("#language", LabeledSelect)
        
        # Force validate all fields regardless of focus state
        input_fields_valid = all([
            full_name.force_validate(),
            email.force_validate(), 
            age.force_validate()
        ])
        
        select_fields_valid = all([
            country.is_valid_selection(),
            gender.is_valid_selection(),
            experience.is_valid_selection(),
            language.is_valid_selection()
        ])
        
        # Set appropriate validation states for selects
        for field in [country, gender, experience, language]:
            if field.is_valid_selection():
                field.set_success_message("Valid")
            else:
                field.set_error_message("Please make a selection")
        
        # Show validation summary
        is_valid = input_fields_valid and select_fields_valid
        output = self.query_one("#output", Static)
        status = "All fields valid!" if is_valid else "Please fix validation errors above"
        output.update(status)


if __name__ == "__main__":
    app = MixedFormDemo()
    print("Mixed Form Demo - LabeledInput + LabeledSelect")
    print("Try different combinations of validation states")
    print("Press Ctrl+C to exit")
    app.run()
