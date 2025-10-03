#!/usr/bin/env python3
"""
test_package.py
===============
Generated: 2025-09-24.1901
Purpose: Test script to validate the textual-compound-widgets package

This script can be used to test the package after installation:
1. Install the package: pip install .
2. Run this test: python test_package.py

This verifies that all imports work correctly and widgets can be created.
"""

def test_imports():
    """Test that all imports work correctly."""
    print("Testing package imports...")
    
    try:
        # Test main widget imports
        from textual_compound_widgets import (
            LabeledInput, LabeledSelect, LabeledSwitch,
            LabeledTextArea, LabeledReadOnly, LabeledGroupSwitch
        )
        print("✅ Widget imports successful")
        
        # Test validation imports
        from textual_compound_widgets.validation import (
            validate_email, validate_name
        )
        print("✅ Validation imports successful")
        
        # Test specific validation modules
        from textual_compound_widgets.validation.validate_age import validate_service_age
        from textual_compound_widgets.validation.validate_phone import validate_phone
        print("✅ Specific validation module imports successful")
        
        return True
        
    except ImportError as e:
        print(f"❌ Import failed: {e}")
        return False


def test_widget_creation():
    """Test that widgets can be created without errors."""
    print("\nTesting widget creation...")
    
    try:
        from textual_compound_widgets import (
            LabeledInput, LabeledSelect, LabeledSwitch,
            LabeledTextArea, LabeledReadOnly, LabeledGroupSwitch
        )
        
        # Test widget creation
        widgets = []
        
        widgets.append(LabeledInput(
            label="Test Input",
            placeholder="Enter text...",
            id="test-input"
        ))
        print("✅ LabeledInput created")
        
        widgets.append(LabeledSelect(
            label="Test Select",
            options=[("Option 1", "opt1"), ("Option 2", "opt2")],
            id="test-select"
        ))
        print("✅ LabeledSelect created")
        
        widgets.append(LabeledSwitch(
            label="Test Switch",
            value=True,
            id="test-switch"
        ))
        print("✅ LabeledSwitch created")
        
        widgets.append(LabeledTextArea(
            label="Test TextArea",
            value="Test content",
            id="test-textarea"
        ))
        print("✅ LabeledTextArea created")
        
        widgets.append(LabeledReadOnly(
            label="Test ReadOnly",
            value="Read-only content",
            id="test-readonly"
        ))
        print("✅ LabeledReadOnly created")
        
        widgets.append(LabeledGroupSwitch(
            group_title="Test Group",
            switches=[
                ("Switch 1", True, "switch1"),
                ("Switch 2", False, "switch2"),
            ]
        ))
        print("✅ LabeledGroupSwitch created")
        
        return True
        
    except Exception as e:
        print(f"❌ Widget creation failed: {e}")
        return False


def test_validation():
    """Test validation functions."""
    print("\nTesting validation functions...")
    
    try:
        from textual_compound_widgets.validation import validate_email, validate_name
        from textual_compound_widgets.validation.validate_age import validate_service_age
        
        # Test email validation
        is_valid, error = validate_email("test@example.com")
        assert is_valid == True, f"Valid email failed: {error}"
        
        is_valid, error = validate_email("invalid-email")
        assert is_valid == False, "Invalid email should fail"
        print("✅ Email validation working")
        
        # Test name validation
        is_valid, error = validate_name("John Doe")
        assert is_valid == True, f"Valid name failed: {error}"
        
        is_valid, error = validate_name("J")
        assert is_valid == False, "Short name should fail"
        print("✅ Name validation working")
        
        # Test age validation
        is_valid, error = validate_service_age("25")
        assert is_valid == True, f"Valid age failed: {error}"
        
        is_valid, error = validate_service_age("12")
        assert is_valid == False, "Age under 13 should fail"
        print("✅ Age validation working")
        
        return True
        
    except Exception as e:
        print(f"❌ Validation test failed: {e}")
        return False


def test_package_info():
    """Test package metadata."""
    print("\nTesting package metadata...")
    
    try:
        import textual_compound_widgets
        
        print(f"✅ Package version: {textual_compound_widgets.__version__}")
        print(f"✅ Package author: {textual_compound_widgets.__author__}")
        print(f"✅ Package description: {textual_compound_widgets.__description__}")
        
        return True
        
    except Exception as e:
        print(f"❌ Package info test failed: {e}")
        return False


def main():
    """Run all tests."""
    print("🧪 Testing textual-compound-widgets package")
    print("=" * 50)
    
    tests = [
        test_imports,
        test_widget_creation, 
        test_validation,
        test_package_info,
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        try:
            if test():
                passed += 1
        except Exception as e:
            print(f"❌ Test {test.__name__} crashed: {e}")
    
    print("\n" + "=" * 50)
    print(f"🎯 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! Package is working correctly.")
        return True
    else:
        print("⚠️  Some tests failed. Check the output above.")
        return False


if __name__ == "__main__":
    success = main()
    exit(0 if success else 1)
