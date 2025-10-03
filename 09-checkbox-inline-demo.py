#!/usr/bin/env python3
"""
09-checkbox-inline-demo.py
==========================
Generated: 2025-10-03
Purpose: Demonstrate LabeledCheckBoxInline widget

This demo showcases the LabeledCheckBoxInline widget where the label appears
beside the checkbox rather than in the border title, providing a more compact
inline layout.

FEATURES DEMONSTRATED:
- Basic inline checkbox
- Required inline checkbox (with asterisk)
- Multiple inline checkboxes in a form
- Horizontal layout with side-by-side checkboxes
- Validation for required checkboxes
"""

from textual.app import App, ComposeResult
from textual.containers import Container, Vertical, Horizontal, ScrollableContainer
from textual.widgets import Header, Footer, Static, Button
from components import LabeledCheckBoxInline


class CheckBoxInlineDemo(App):
    """Demo application for LabeledCheckBoxInline widget."""

    CSS_PATH = "compound_widgets.tcss"
    TITLE = "LabeledCheckBoxInline Demo"

    def compose(self) -> ComposeResult:
        """Create the UI layout."""
        yield Header()

        with Container(id="instructions-container"):
            yield Static(
                "[bold]LabeledCheckBoxInline Demo[/bold]\n\n"
                "This demo shows checkboxes with inline labels (beside the checkbox).\n\n"
                "• Compact design with label beside the checkbox\n"
                "• Required fields show an asterisk (*) after the label\n"
                "• Validation styling with colored borders (blue/red/green)\n"
                "• Works great in horizontal layouts for side-by-side checkboxes\n"
                "• Click Submit to validate required checkboxes",
                classes="section-header"
            )

        with Container(id="main-container"):
            with ScrollableContainer(id="form-section"):
                # Section 1: Inline Checkboxes
                yield Static("═══ Inline Checkboxes ═══", classes="section-header")

                yield LabeledCheckBoxInline(
                    label="Subscribe to newsletter",
                    value=False,
                    id="newsletter"
                )

                yield LabeledCheckBoxInline(
                    label="Enable notifications",
                    value=True,
                    id="notifications"
                )

                yield LabeledCheckBoxInline(
                    label="Remember my preferences",
                    value=False,
                    id="remember"
                )

                yield LabeledCheckBoxInline(
                    label="I accept the Terms and Conditions",
                    value=False,
                    required=True,
                    id="terms-inline"
                )

                yield LabeledCheckBoxInline(
                    label="I agree to the Privacy Policy",
                    value=False,
                    required=True,
                    id="privacy-inline"
                )

                # Section 2: Horizontal Layout - Two checkboxes side-by-side
                yield Static("═══ Horizontal Layout (Side-by-Side) ═══", classes="section-header")

                with Horizontal():
                    yield LabeledCheckBoxInline(
                        label="Subscribe to newsletter",
                        value=False,
                        id="newsletter-h1"
                    )
                    yield LabeledCheckBoxInline(
                        label="Enable notifications",
                        value=True,
                        id="notifications-h1"
                    )

                with Horizontal():
                    yield LabeledCheckBoxInline(
                        label="I accept the Terms",
                        value=False,
                        required=True,
                        id="terms-h2"
                    )
                    yield LabeledCheckBoxInline(
                        label="I accept the Privacy Policy",
                        value=False,
                        required=True,
                        id="privacy-h2"
                    )

                # Section 3: Mixed Usage Example
                yield Static("═══ Mixed Form Example ═══", classes="section-header")

                yield LabeledCheckBoxInline(
                    label="Send me weekly updates",
                    value=False,
                    id="weekly"
                )

                yield LabeledCheckBoxInline(
                    label="Send me promotional offers",
                    value=False,
                    id="promo"
                )

                yield LabeledCheckBoxInline(
                    label="I am at least 18 years old",
                    value=False,
                    required=True,
                    id="age-verify"
                )

                # Button section
                with Container(id="button-section"):
                    yield Button("Submit", variant="primary", id="submit")
                    yield Button("Clear All", variant="default", id="clear")
                    yield Button("Check All", variant="default", id="check-all")

        yield Footer()

    def on_button_pressed(self, event: Button.Pressed) -> None:
        """Handle button presses."""
        if event.button.id == "submit":
            self.validate_form()
        elif event.button.id == "clear":
            self.clear_all_checkboxes()
        elif event.button.id == "check-all":
            self.check_all_checkboxes()

    def validate_form(self) -> None:
        """Validate all required checkboxes."""
        # Get all required checkboxes
        required_checkboxes = [
            self.query_one("#terms-inline", LabeledCheckBoxInline),
            self.query_one("#privacy-inline", LabeledCheckBoxInline),
            self.query_one("#terms-h2", LabeledCheckBoxInline),
            self.query_one("#privacy-h2", LabeledCheckBoxInline),
            self.query_one("#age-verify", LabeledCheckBoxInline),
        ]

        all_valid = True

        # Validate all required checkboxes
        for checkbox in required_checkboxes:
            if not checkbox.validate_content():
                all_valid = False

        if all_valid:
            self.notify("✓ All required checkboxes are checked!", severity="information")
        else:
            self.notify("✗ Please check all required checkboxes", severity="error")

    def clear_all_checkboxes(self) -> None:
        """Uncheck all checkboxes."""
        for checkbox in self.query(LabeledCheckBoxInline):
            checkbox.uncheck()
            checkbox.clear_validation()

        self.notify("All checkboxes cleared", severity="information")

    def check_all_checkboxes(self) -> None:
        """Check all checkboxes."""
        for checkbox in self.query(LabeledCheckBoxInline):
            checkbox.check()

        self.notify("All checkboxes checked", severity="information")

    def on_labeled_check_box_inline_changed(self, event: LabeledCheckBoxInline.Changed) -> None:
        """Handle checkbox changes."""
        checkbox = event.labeled_checkbox
        state = "checked" if event.value else "unchecked"
        self.notify(f"Checkbox '{checkbox.label}' {state}", timeout=1)


if __name__ == "__main__":
    app = CheckBoxInlineDemo()
    app.run()
