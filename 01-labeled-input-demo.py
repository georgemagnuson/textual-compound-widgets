#!/usr/bin/env python3
"""
01-labeled-input-demo.py
========================
Generated: 2025-09-16.0016
Purpose: Demonstrate the reusable LabeledInput widget with blue/white theme

LEARNING OBJECTIVES:
- Use the new LabeledInput component
- Understand compound widget architecture
- See consistent blue/white theming in action
- Learn reusable component patterns

KEY CONCEPTS:
- LabeledInput: Custom widget extending Input with border labels
- Component reusability and consistent design
- Professional form layouts with minimal code
- Status feedback and validation patterns

WHAT THIS DEMONSTRATES:
- Clean, compact form field design using border titles
- Blue/white professional theme implementation
- Multiple labeled inputs working together
- Validation feedback with visual status changes

NEXT STEPS:
- 02-form-validation.py: Advanced validation patterns
- 03-compound-widgets.py: Building more complex components
"""

import sys
import os

# Add the parent directory to the path so we can import components
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from textual.app import App, ComposeResult
from textual.containers import Horizontal, Vertical
from textual.widgets import Button, Header, Footer, Static
from textual import on

from components import LabeledInput


class LabeledInputDemo(App):
    """Demonstrate the LabeledInput widget with blue/white theme."""
    
    TITLE = "LabeledInput Demo - Textual Learning"
    
    # Blue/white theme CSS for the overall app
    CSS = """
    Screen {
        align: center middle;
    }
    
    #main-container {
        width: 70%;
        height: auto;
        border: heavy #60a5fa;
        padding: 2;
        margin: 1;
    }
    
    #form-section {
        margin: 1 0;
    }
    
    #button-section {
        margin: 2 0;
    }
    
    #output-section {
        border: solid #9ca3af;
        padding: 1;
        margin: 1 0;
        min-height: 4;
    }
    
    Button {
        margin: 0 1;
    }
    
    Button.-primary {
        background: #3b82f6;
        color: white;
    }
    
    Button.-primary:hover {
        background: #60a5fa;
    }
    
    Button.-secondary {
        background: #9ca3af;
        color: white;
    }
    
    Button.-secondary:hover {
        background: #6b7280;
    }
    """
    
    def compose(self) -> ComposeResult:
        """Define the UI structure using LabeledInput widgets."""
        yield Header()
        
        # Main form container
        with Vertical(id="main-container"):
            # Form section with multiple labeled inputs
            with Vertical(id="form-section"):
                yield LabeledInput(
                    label="First Name",
                    placeholder="Enter your first name...",
                    id="first-name"
                )
                
                yield LabeledInput(
                    label="Last Name", 
                    placeholder="Enter your last name...",
                    id="last-name"
                )
                
                yield LabeledInput(
                    label="Email",
                    placeholder="your.email@example.com",
                    id="email"
                )
                
                yield LabeledInput(
                    label="Age",
                    placeholder="25",
                    type="integer",
                    id="age"
                )
            
            # Button section
            with Horizontal(id="button-section"):
                yield Button("Submit Form", id="submit-btn", classes="-primary")
                yield Button("Clear All", id="clear-btn", classes="-secondary")
                yield Button("Test Validation", id="validate-btn", classes="-secondary")
            
            # Output section
            with Vertical(id="output-section"):
                yield Static("", id="output")
        
        yield Footer()
    
    def on_mount(self) -> None:
        """Set up the form container styling after mounting."""
        main_container = self.query_one("#main-container", Vertical)
        main_container.border_title = "User Registration Form"
        main_container.border_subtitle = "All fields are required"
        main_container.styles.border_title_align = "center"
        
        output_section = self.query_one("#output-section", Vertical)
        output_section.border_title = "Form Output"
        output_section.styles.border_title_align = "left"
    
    @on(Button.Pressed, "#submit-btn")
    def submit_form(self, event: Button.Pressed) -> None:
        """Handle form submission with validation."""
        # Get all the inputs
        first_name = self.query_one("#first-name", LabeledInput)
        last_name = self.query_one("#last-name", LabeledInput)
        email = self.query_one("#email", LabeledInput)
        age = self.query_one("#age", LabeledInput)
        output = self.query_one("#output", Static)
        
        # Clear previous status messages
        for input_widget in [first_name, last_name, email, age]:
            input_widget.clear_status()
        
        # Basic validation
        is_valid = True
        
        if not first_name.value.strip():
            first_name.set_error_message("First name is required")
            is_valid = False
        
        if not last_name.value.strip():
            last_name.set_error_message("Last name is required")
            is_valid = False
        
        if not email.value.strip():
            email.set_error_message("Email is required")
            is_valid = False
        elif "@" not in email.value:
            email.set_error_message("Invalid email format")
            is_valid = False
        
        if not age.value.strip():
            age.set_error_message("Age is required")
            is_valid = False
        
        if is_valid:
            # Show success messages
            first_name.set_success_message("Valid")
            last_name.set_success_message("Valid")
            email.set_success_message("Valid")
            age.set_success_message("Valid")
            
            # Display form data
            output.update(
                f"Form Submitted Successfully!\n\n"
                f"Name: {first_name.value} {last_name.value}\n"
                f"Email: {email.value}\n" 
                f"Age: {age.value}"
            )
        else:
            output.update("Please fix the errors above and try again.")
    
    @on(Button.Pressed, "#clear-btn")
    def clear_form(self, event: Button.Pressed) -> None:
        """Clear all form fields and status messages."""
        inputs = self.query(LabeledInput)
        output = self.query_one("#output", Static)
        
        for input_widget in inputs:
            input_widget.value = ""
            input_widget.clear_status()
        
        output.update("")
        
        # Focus the first input
        self.query_one("#first-name", LabeledInput).focus()
    
    @on(Button.Pressed, "#validate-btn")
    def test_validation(self, event: Button.Pressed) -> None:
        """Demonstrate validation feedback without form submission."""
        first_name = self.query_one("#first-name", LabeledInput)
        email = self.query_one("#email", LabeledInput)
        age = self.query_one("#age", LabeledInput)
        output = self.query_one("#output", Static)
        
        # Demo different validation states
        first_name.set_success_message("Looks good!")
        email.set_error_message("Please include @ symbol")
        age.set_validation_state("valid")
        
        output.update(
            "Validation Demo:\n"
            "- First Name: Success state with message\n"
            "- Email: Error state with message\n"
            "- Age: Valid state without message"
        )


if __name__ == "__main__":
    app = LabeledInputDemo()
    print("Blue/White LabeledInput Component Demo")
    print("Try the buttons to see validation feedback")
    print("Press Ctrl+C to exit")
    app.run()
