#!/usr/bin/env python3
"""
07-sanitizer-demo.py
====================
Generated: 2025-10-02
Purpose: Interactive demo of content sanitization for security

This demo shows how the sanitizer protects against malicious input:
- ANSI escape sequences (terminal manipulation)
- Control characters (null bytes, bell, etc.)
- Non-printable Unicode characters

Try pasting malicious content into the input field to see sanitization in action.

FEATURES:
- Live comparison: Raw input vs. Sanitized output
- Multiple test cases for common injection attacks
- Color-coded display: Red (dangerous) vs. Green (safe)
"""

from textual.app import App, ComposeResult
from textual.containers import Container, Vertical, Horizontal
from textual.widgets import Header, Footer, Button, Static
from textual.binding import Binding
from textual import on

from components import LabeledInput, LabeledReadOnly, LabeledReadOnlyArea
from components.sanitizer import (
    sanitize_for_input_widget,
    validate_safe_string
)


class SanitizerDemoApp(App):
    """Interactive demo showing content sanitization."""

    CSS_PATH = "compound_widgets.tcss"
    TITLE = "Content Sanitizer Demo"
    SUB_TITLE = "Security Protection Against Malicious Input"

    BINDINGS = [
        Binding("escape", "quit", "Quit", priority=True),
        Binding("t", "load_test", "Load Test Case", priority=True),
        Binding("c", "clear", "Clear", priority=True),
    ]

    # Malicious test cases
    TEST_CASES = [
        ("ANSI Color Escape", "\x1b[31mRed Text\x1b[0m Normal"),
        ("Screen Clear", "\x1b[2J\x1b[HClear Screen Attack"),
        ("Cursor Position", "Move\x1b[10;10H cursor"),
        ("Null Byte", "Null\x00Byte\x00Injection"),
        ("Bell Spam", "Annoying\x07\x07\x07 bells"),
        ("Zero-Width", "Hidden\u200bContent\u200bHere"),
        ("Control Chars", "Test\x01\x02\x03\x04\x05"),
        ("Newline Inject", "Line1\nLine2\nLine3"),
        ("Mixed Attack", "\x1b[1;31mRed\x00null\x07bell\u200bzero"),
    ]

    def __init__(self):
        super().__init__()
        self.current_test_index = 0

    CSS = """
    Screen {
        background: $surface;
    }

    #instructions {
        margin: 1 2;
        padding: 1;
        border: thick $primary;
        background: $surface-lighten-1;
    }

    #input-section {
        margin: 1 2;
        padding: 1;
        border: solid $accent;
    }

    #output-section {
        margin: 1 2;
        padding: 1;
        border: solid $success;
    }

    #buttons {
        margin: 1 2;
        height: auto;
        align: center middle;
    }

    Button {
        margin: 0 1;
    }

    .section-header {
        text-align: center;
        text-style: bold;
        color: $text;
        margin: 0 0 1 0;
        padding: 1;
        background: $primary;
    }

    .danger {
        border: solid $error !important;
    }

    .safe {
        border: solid $success !important;
    }

    #status {
        text-align: center;
        padding: 1;
        margin: 1 2;
    }

    .status-danger {
        background: $error;
        color: $text;
        text-style: bold;
    }

    .status-safe {
        background: $success;
        color: $text;
        text-style: bold;
    }
    """

    def compose(self) -> ComposeResult:
        """Create the demo interface."""
        yield Header()

        # Instructions
        with Container(id="instructions"):
            yield Static("🛡️ Security Sanitizer Demo", classes="section-header")
            yield LabeledReadOnlyArea(
                label="How It Works",
                value="Type or paste content in the input field below. The sanitizer will remove ANSI escapes, control characters, and non-printable Unicode. Press 'T' to load test cases with malicious content.",
                min_height=2,
                max_height=4,
                id="instructions-text"
            )

        # Input section
        with Container(id="input-section"):
            yield Static("⚠️ Raw Input (Potentially Dangerous)", classes="section-header")
            yield LabeledInput(
                label="Test Input",
                placeholder="Type or paste text here...",
                id="raw-input"
            )
            yield LabeledReadOnlyArea(
                label="Raw Content (repr)",
                value="(empty)",
                min_height=2,
                max_height=5,
                id="raw-display"
            )

        # Output section
        with Container(id="output-section"):
            yield Static("✅ Sanitized Output (Safe)", classes="section-header")
            yield LabeledReadOnly(
                label="Sanitized Result",
                value="(empty)",
                id="sanitized-output"
            )
            yield LabeledReadOnlyArea(
                label="Sanitized Content (repr)",
                value="(empty)",
                min_height=2,
                max_height=5,
                id="sanitized-display"
            )

        # Status indicator
        yield Static("", id="status")

        # Buttons
        with Horizontal(id="buttons"):
            yield Button("Load Test Case (T)", id="test-btn", variant="primary")
            yield Button("Clear (C)", id="clear-btn")

        yield Footer()

    @on(LabeledInput.Changed)
    def on_input_changed(self, event: LabeledInput.Changed) -> None:
        """Handle input changes and sanitize content."""
        if event.input.id == "raw-input":
            raw_value = event.value

            # Update raw display
            raw_display = self.query_one("#raw-display", LabeledReadOnlyArea)
            raw_display.set_value(repr(raw_value))

            if raw_value:
                # Sanitize the input
                sanitized = sanitize_for_input_widget(raw_value)

                # Update sanitized output
                output = self.query_one("#sanitized-output", LabeledReadOnly)
                output.set_value(sanitized)

                sanitized_display = self.query_one("#sanitized-display", LabeledReadOnlyArea)
                sanitized_display.set_value(repr(sanitized))

                # Update status
                is_safe = validate_safe_string(raw_value)
                self.update_status(is_safe, raw_value, sanitized)

                # Update input styling
                input_widget = self.query_one("#raw-input", LabeledInput)
                if is_safe:
                    input_widget.remove_class("danger")
                    input_widget.add_class("safe")
                else:
                    input_widget.remove_class("safe")
                    input_widget.add_class("danger")
            else:
                # Clear outputs
                self.clear_outputs()

    def update_status(self, is_safe: bool, raw: str, sanitized: str) -> None:
        """Update the status message."""
        status = self.query_one("#status", Static)

        if is_safe:
            status.update("✅ Input is safe - No dangerous characters detected")
            status.remove_class("status-danger")
            status.add_class("status-safe")
        else:
            chars_removed = len(raw) - len(sanitized)
            status.update(f"⚠️ DANGER DETECTED - {chars_removed} dangerous character(s) removed")
            status.remove_class("status-safe")
            status.add_class("status-danger")

    def clear_outputs(self) -> None:
        """Clear all output displays."""
        self.query_one("#raw-display", LabeledReadOnlyArea).set_value("(empty)")
        self.query_one("#sanitized-output", LabeledReadOnly).set_value("(empty)")
        self.query_one("#sanitized-display", LabeledReadOnlyArea).set_value("(empty)")
        self.query_one("#status", Static).update("")
        self.query_one("#status", Static).remove_class("status-safe", "status-danger")

    def action_load_test(self) -> None:
        """Load the next test case."""
        test_name, test_content = self.TEST_CASES[self.current_test_index]

        # Update input field
        input_widget = self.query_one("#raw-input", LabeledInput)
        input_widget.value = test_content

        # Show notification
        self.notify(f"Loaded test case: {test_name}", severity="information")

        # Cycle to next test case
        self.current_test_index = (self.current_test_index + 1) % len(self.TEST_CASES)

    def action_clear(self) -> None:
        """Clear all fields."""
        self.query_one("#raw-input", LabeledInput).value = ""
        self.clear_outputs()
        self.notify("Cleared", severity="information")

    def action_quit(self) -> None:
        """Quit the application."""
        self.exit()


if __name__ == "__main__":
    app = SanitizerDemoApp()
    app.run()
