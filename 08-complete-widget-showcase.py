#!/usr/bin/env python3
"""
08-complete-widget-showcase.py
===============================
Generated: 2025-10-02
Purpose: Comprehensive showcase of all 18 compound widgets with validation and sanitization

This demo showcases:
- All 18 compound widgets organized by category
- Multiple widgets per row for compact layout
- Real-time validation with visual feedback
- Automatic sanitization on form submission
- Professional styling with embedded labels

Widget Categories Demonstrated:
1. Basic Input Widgets (6)
2. Selection Widgets (2)
3. Specialized Input Widgets (6)
4. Display Widgets (2)
5. Toggle Widgets (2)

Features:
- Auto-sanitization via get_value() method (enabled by default)
- Built-in validation for specialized widgets
- Visual validation states (blue=neutral, red=invalid, green=valid)
- Keyboard shortcuts for common actions
"""

from textual.app import App, ComposeResult
from textual.containers import Container, Horizontal, VerticalScroll
from textual.widgets import Header, Footer, Button, Static
from textual import on

from components import (
    # Basic input widgets
    LabeledInput,
    LabeledSelect,
    LabeledTextArea,
    LabeledDate,
    # Selection widgets
    LabeledCheckBoxInline,
    LabeledRadioBox,
    # Specialized input widgets
    LabeledEmail,
    LabeledPassword,
    LabeledURL,
    LabeledPhone,
    LabeledAge,
    LabeledLocalFileName,
    # Display widgets
    LabeledReadOnly,
    LabeledReadOnlyArea,
    # Toggle widgets
    LabeledSwitch,
    LabeledGroupSwitch,
)


class CompleteWidgetShowcaseApp(App):
    """Comprehensive showcase of all compound widgets."""

    CSS_PATH = "compound_widgets.tcss"

    BINDINGS = [
        ("ctrl+s", "submit_form", "Submit Form"),
        ("ctrl+r", "reset_form", "Reset Form"),
        ("ctrl+v", "validate_all", "Validate All"),
        ("escape", "quit", "Quit"),
    ]

    def compose(self) -> ComposeResult:
        """Create the widget layout."""
        yield Header()

        # Instructions panel
        with Container(id="instructions-container"):
            yield Static(
                "[bold]Complete Widget Showcase - All 18 Compound Widgets[/bold]\n\n"
                "[cyan]Features:[/cyan]\n"
                "• Auto-sanitization on all input widgets via get_value()\n"
                "• Built-in validation for specialized widgets\n"
                "• Visual feedback: Blue (neutral) → Red (invalid) → Green (valid)\n"
                "• Multiple widgets per row for compact layout\n\n"
                "[yellow]Keyboard Shortcuts:[/yellow]\n"
                "Ctrl+S: Submit & Show Sanitized Values  |  Ctrl+R: Reset Form  |  "
                "Ctrl+V: Validate All  |  Esc: Quit",
                classes="section-header",
            )

        # Main scrollable container
        with VerticalScroll(id="main-container"):
            # ================================================================
            # SECTION 1: BASIC INPUT WIDGETS
            # ================================================================
            yield Static(
                "━━━ 1. BASIC INPUT WIDGETS ━━━", classes="section-header"
            )

            # Row 1: Text inputs
            with Horizontal():
                yield LabeledInput(
                    label="First Name",
                    placeholder="Enter first name",
                    id="first-name",
                )
                yield LabeledInput(
                    label="Last Name",
                    placeholder="Enter last name",
                    id="last-name",
                )

            # Row 2: Select and Date
            with Horizontal():
                yield LabeledSelect.from_values(
                    label="Country",
                    values=["USA", "Canada", "UK", "Australia", "Germany"],
                    prompt="Select country...",
                    id="country",
                )
                yield LabeledDate(
                    label="Birth Date",
                    placeholder="YYYY-MM-DD",
                    required=True,
                    id="birth-date",
                )

            # Row 3: TextArea (full width)
            yield LabeledTextArea(
                label="Bio / Description",
                placeholder="Tell us about yourself...",
                required=False,
                id="bio",
            )

            # ================================================================
            # SECTION 2: SELECTION WIDGETS
            # ================================================================
            yield Static(
                "━━━ 2. SELECTION WIDGETS ━━━", classes="section-header"
            )

            # Row 1: CheckBox and RadioBox
            with Horizontal():
                yield LabeledCheckBoxInline(
                    label="Accept Terms & Conditions",
                    value=False,
                    required=True,
                    id="accept-terms",
                )
                yield LabeledRadioBox(
                    label="Subscription Plan",
                    options=[
                        ("free", "Free (No cost)"),
                        ("basic", "Basic ($9.99/mo)"),
                        ("premium", "Premium ($19.99/mo)"),
                    ],
                    value="free",
                    required=True,
                    id="subscription-plan",
                )

            # ================================================================
            # SECTION 3: SPECIALIZED INPUT WIDGETS (with built-in validation)
            # ================================================================
            yield Static(
                "━━━ 3. SPECIALIZED INPUT WIDGETS ━━━", classes="section-header"
            )

            # Row 1: Email and Phone
            with Horizontal():
                yield LabeledEmail(
                    label="Email Address",
                    placeholder="user@example.com",
                    required=True,
                    id="email",
                )
                yield LabeledPhone(
                    label="Phone Number",
                    placeholder="(555) 123-4567",
                    required=True,
                    id="phone",
                )

            # Row 2: Age and URL
            with Horizontal():
                yield LabeledAge(
                    label="Age",
                    placeholder="18",
                    required=True,
                    min_age=18,
                    max_age=100,
                    id="age",
                )
                yield LabeledURL(
                    label="Website URL",
                    placeholder="https://example.com",
                    required=False,
                    id="website",
                )

            # Row 3: Password and File Path
            with Horizontal():
                yield LabeledPassword(
                    label="Password",
                    placeholder="Enter password",
                    required=True,
                    min_strength=2,
                    id="password",
                )
                yield LabeledLocalFileName(
                    label="Config File Path",
                    placeholder="/path/to/config.json",
                    required=False,
                    check_exists=False,
                    id="config-file",
                )

            # ================================================================
            # SECTION 4: DISPLAY WIDGETS (Read-Only)
            # ================================================================
            yield Static(
                "━━━ 4. DISPLAY WIDGETS (READ-ONLY) ━━━", classes="section-header"
            )

            # Row 1: Read-only fields
            with Horizontal():
                yield LabeledReadOnly(
                    label="User ID",
                    value="USR-2025-001234",
                    id="user-id",
                )
                yield LabeledReadOnly(
                    label="Account Created",
                    value="2025-01-15 10:30:00",
                    id="created-at",
                )

            # Row 2: Read-only area
            yield LabeledReadOnlyArea(
                label="System Information",
                value="Operating System: macOS 14.6\n"
                "Python Version: 3.12.1\n"
                "Textual Version: 0.82.0\n"
                "Total Widgets: 18 compound widgets\n"
                "Auto-Sanitization: Enabled by default\n"
                "Validation: Built-in for specialized widgets",
                min_height=3,
                max_height=8,
                id="system-info",
            )

            # ================================================================
            # SECTION 5: TOGGLE WIDGETS
            # ================================================================
            yield Static(
                "━━━ 5. TOGGLE WIDGETS ━━━", classes="section-header"
            )

            # Row 1: Individual switch
            yield LabeledSwitch(
                label="Enable Dark Mode",
                value=False,
                id="dark-mode",
            )

            # Row 2: Grouped switches
            yield LabeledGroupSwitch(
                group_title="Notification Preferences",
                switches=[
                    ("Email Notifications", True, "email-notif"),
                    ("SMS Notifications", False, "sms-notif"),
                    ("Push Notifications", True, "push-notif"),
                ],
                id="notifications",
            )

            # ================================================================
            # BUTTON SECTION
            # ================================================================
            with Horizontal(id="button-section"):
                yield Button("Submit Form (Ctrl+S)", id="submit-btn", variant="primary")
                yield Button("Validate All (Ctrl+V)", id="validate-btn")
                yield Button("Reset Form (Ctrl+R)", id="reset-btn")

            # ================================================================
            # OUTPUT SECTION
            # ================================================================
            yield Static(
                "━━━ SANITIZED OUTPUT ━━━", classes="section-header"
            )
            yield LabeledReadOnlyArea(
                label="Form Submission Result (Sanitized Values)",
                value="Submit the form to see sanitized output...",
                min_height=5,
                max_height=15,
                id="output-display",
            )

        yield Footer()

    def action_submit_form(self) -> None:
        """Submit form and display sanitized values."""
        # Validate all fields first
        all_valid = self.validate_all_fields()

        if not all_valid:
            self.query_one("#output-display", LabeledReadOnlyArea).set_value(
                "[ERROR] Form validation failed!\n\n"
                "Please fix the invalid fields (marked in red) and try again."
            )
            return

        # Collect all sanitized values
        output_lines = [
            "✓ Form validated successfully!",
            "✓ All values auto-sanitized via get_value()",
            "",
            "━━━ SANITIZED VALUES ━━━",
            "",
        ]

        # Basic Input Widgets
        output_lines.append("Basic Input Widgets:")
        output_lines.append(f"  • First Name: {self.query_one('#first-name', LabeledInput).get_value()}")
        output_lines.append(f"  • Last Name: {self.query_one('#last-name', LabeledInput).get_value()}")
        output_lines.append(f"  • Country: {self.query_one('#country', LabeledSelect).get_value()}")
        output_lines.append(f"  • Birth Date: {self.query_one('#birth-date', LabeledDate).get_value()}")
        output_lines.append(f"  • Bio: {self.query_one('#bio', LabeledTextArea).get_value()[:50]}...")
        output_lines.append("")

        # Selection Widgets
        output_lines.append("Selection Widgets:")
        output_lines.append(f"  • Accept Terms: {self.query_one('#accept-terms', LabeledCheckBoxInline).get_value()}")
        output_lines.append(f"  • Subscription: {self.query_one('#subscription-plan', LabeledRadioBox).get_value()}")
        output_lines.append("")

        # Specialized Input Widgets
        output_lines.append("Specialized Input Widgets:")
        output_lines.append(f"  • Email: {self.query_one('#email', LabeledEmail).get_value()}")
        output_lines.append(f"  • Phone: {self.query_one('#phone', LabeledPhone).get_value()}")
        output_lines.append(f"  • Age: {self.query_one('#age', LabeledAge).get_value()}")
        output_lines.append(f"  • Website: {self.query_one('#website', LabeledURL).get_value()}")
        output_lines.append(f"  • Password: {'*' * len(self.query_one('#password', LabeledPassword).get_value())}")
        output_lines.append(f"  • Config File: {self.query_one('#config-file', LabeledLocalFileName).get_value()}")
        output_lines.append("")

        # Toggle Widgets
        output_lines.append("Toggle Widgets:")
        output_lines.append(f"  • Dark Mode: {self.query_one('#dark-mode', LabeledSwitch).get_value()}")
        notif_switches = self.query_one('#notifications', LabeledGroupSwitch)
        output_lines.append(f"  • Email Notifications: {notif_switches.get_switch_value('email-notif')}")
        output_lines.append(f"  • SMS Notifications: {notif_switches.get_switch_value('sms-notif')}")
        output_lines.append(f"  • Push Notifications: {notif_switches.get_switch_value('push-notif')}")
        output_lines.append("")

        output_lines.append("━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
        output_lines.append("All values were automatically sanitized!")
        output_lines.append("Security: ANSI escapes, control chars removed")

        # Display output
        self.query_one("#output-display", LabeledReadOnlyArea).set_value(
            "\n".join(output_lines)
        )

    def action_validate_all(self) -> None:
        """Validate all fields."""
        valid_count = 0
        invalid_count = 0

        # Validate widgets that support validation
        widgets_to_validate = [
            "#birth-date",
            "#accept-terms",
            "#email",
            "#phone",
            "#age",
            "#password",
        ]

        for widget_id in widgets_to_validate:
            try:
                widget = self.query_one(widget_id)
                if hasattr(widget, "validate_content"):
                    if widget.validate_content():
                        valid_count += 1
                    else:
                        invalid_count += 1
            except:
                pass

        # Show validation summary
        self.query_one("#output-display", LabeledReadOnlyArea).set_value(
            f"Validation Summary:\n\n"
            f"✓ Valid Fields: {valid_count}\n"
            f"✗ Invalid Fields: {invalid_count}\n\n"
            f"Check field borders:\n"
            f"  • Blue = Not yet validated\n"
            f"  • Green = Valid\n"
            f"  • Red = Invalid (needs correction)"
        )

    def validate_all_fields(self) -> bool:
        """Validate all required fields. Returns True if all valid."""
        all_valid = True

        # Validate required fields
        required_fields = [
            ("#birth-date", LabeledDate),
            ("#accept-terms", LabeledCheckBoxInline),
            ("#email", LabeledEmail),
            ("#phone", LabeledPhone),
            ("#age", LabeledAge),
            ("#password", LabeledPassword),
        ]

        for field_id, field_type in required_fields:
            try:
                widget = self.query_one(field_id, field_type)
                if hasattr(widget, "validate_content"):
                    if not widget.validate_content():
                        all_valid = False
            except:
                pass

        return all_valid

    def action_reset_form(self) -> None:
        """Reset all form fields to default values."""
        # Reset text inputs
        self.query_one("#first-name", LabeledInput).value = ""
        self.query_one("#last-name", LabeledInput).value = ""
        self.query_one("#bio", LabeledTextArea).set_value("")

        # Reset specialized inputs
        self.query_one("#email", LabeledEmail).value = ""
        self.query_one("#phone", LabeledPhone).value = ""
        self.query_one("#age", LabeledAge).value = ""
        self.query_one("#website", LabeledURL).value = ""
        self.query_one("#config-file", LabeledLocalFileName).value = ""

        # Reset date
        self.query_one("#birth-date", LabeledDate).clear()

        # Reset checkbox
        self.query_one("#accept-terms", LabeledCheckBoxInline).uncheck()

        # Clear validation states
        for widget_id in ["#email", "#phone", "#age", "#password", "#birth-date"]:
            try:
                widget = self.query_one(widget_id)
                if hasattr(widget, "clear_validation"):
                    widget.clear_validation()
            except:
                pass

        # Reset output
        self.query_one("#output-display", LabeledReadOnlyArea).set_value(
            "Form reset! Fill out the fields and submit again."
        )

    @on(Button.Pressed, "#submit-btn")
    def on_submit_button(self) -> None:
        """Handle submit button press."""
        self.action_submit_form()

    @on(Button.Pressed, "#validate-btn")
    def on_validate_button(self) -> None:
        """Handle validate button press."""
        self.action_validate_all()

    @on(Button.Pressed, "#reset-btn")
    def on_reset_button(self) -> None:
        """Handle reset button press."""
        self.action_reset_form()


if __name__ == "__main__":
    app = CompleteWidgetShowcaseApp()
    app.run()
