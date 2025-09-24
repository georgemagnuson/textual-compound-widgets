"""
validation_example.py
=====================
Generated: 2025-09-24.1420
Purpose: Example of using the modular validation system

This example shows how to use the validation modules in a form demo.
"""

# Import the validation functions
from validation import validate_email, validate_name, validate_age

def setup_form_validation():
    """Example of setting up form validation with the new modules."""
    
    # Name validation - using the modular validator
    def name_validator(value: str):
        is_valid, error = validate_name(value)
        return is_valid, error
    
    # Email validation - using the modular validator
    def email_validator(value: str):
        is_valid, error = validate_email(value)
        return is_valid, error
    
    # Age validation - using the service age validator (13-120)
    def age_validator(value: str):
        from validation.validate_age import validate_service_age
        is_valid, error = validate_service_age(value)
        return is_valid, error
    
    # Apply to widgets (example)
    # widget.set_custom_validator(name_validator)
    # widget.set_custom_validator(email_validator)  
    # widget.set_custom_validator(age_validator)
    
    return name_validator, email_validator, age_validator

if __name__ == "__main__":
    # Test the validators
    name_validator, email_validator, age_validator = setup_form_validation()
    
    print("Testing validators:")
    print("Name 'John Doe':", name_validator("John Doe"))
    print("Email 'user@example.com':", email_validator("user@example.com"))
    print("Age '25':", age_validator("25"))
    print("Age '12':", age_validator("12"))  # Should fail (under 13)
