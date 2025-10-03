#!/usr/bin/env python3
"""
06-instructions-readonly-demo.py
=================================
Generated: 2025-10-02
Purpose: Demo showcasing LabeledReadOnlyArea and LabeledReadOnly widgets

This demo demonstrates:
- LabeledReadOnlyArea for longer instructional text with scrolling
- LabeledReadOnly for short single-line data display
- Clean layout for read-only data presentation
- Use case: dashboards, system status, user profiles, etc.

FEATURES:
- Instructions use LabeledReadOnlyArea (auto-height with min/max + scrollbar)
- Data fields use LabeledReadOnly (fixed height for single values)
- Light grey styling indicates non-editable content
- Consistent visual design with other form widgets
"""

from textual.app import App, ComposeResult
from textual.containers import Container, Vertical
from textual.widgets import Header, Footer, Static
from textual.binding import Binding
from components import LabeledReadOnly, LabeledReadOnlyArea
from datetime import datetime


class InstructionsReadOnlyDemo(App):
    """Demo app showcasing instructions and read-only data display."""

    CSS_PATH = "compound_widgets.tcss"
    TITLE = "Instructions & ReadOnly Demo"
    SUB_TITLE = "System Information Display"

    BINDINGS = [
        Binding("escape", "quit", "Quit", priority=True),
        Binding("r", "refresh_data", "Refresh Data", priority=True),
    ]

    CSS = """
    Screen {
        background: $surface;
    }

    #instructions-container {
        margin: 1 2;
        padding: 1;
        border: thick $primary;
        background: $surface-lighten-1;
    }

    #data-container {
        margin: 1 2;
        padding: 1;
        border: solid $accent;
    }

    .section-header {
        text-align: center;
        text-style: bold;
        color: $text;
        margin: 0 0 1 0;
        padding: 1;
        background: $primary;
    }

    .subsection-header {
        text-style: bold;
        color: $accent;
        margin: 1 0 0 0;
    }
    """

    def compose(self) -> ComposeResult:
        """Create the demo interface."""
        yield Header()

        # Instructions Section
        with Container(id="instructions-container"):
            yield Static("📖 Instructions", classes="section-header")
            yield LabeledReadOnlyArea(
                label="Purpose",
                value="This demo shows how to display read-only information with clear instructions. Perfect for dashboards, system status, and user profiles.",
                min_height=3,
                max_height=8,
                id="purpose"
            )
            yield LabeledReadOnlyArea(
                label="Navigation",
                value="Press 'R' to refresh the timestamp | Press 'Escape' to quit the application",
                min_height=2,
                max_height=5,
                id="navigation"
            )
            yield LabeledReadOnlyArea(
                label="Widget Features",
                value="LabeledReadOnly widgets use light grey styling to indicate non-editable content while maintaining visual consistency with input fields. LabeledReadOnlyArea extends this with scrollable content for longer text.",
                min_height=3,
                max_height=8,
                id="features"
            )

        # Data Display Section
        with Container(id="data-container"):
            with Vertical():
                yield Static("📊 System Information", classes="section-header")

                # User Information
                yield Static("User Profile", classes="subsection-header")
                yield LabeledReadOnly(
                    label="User ID",
                    value="USR-2025-001234",
                    id="user-id"
                )
                yield LabeledReadOnly(
                    label="Full Name",
                    value="Jane Doe",
                    id="full-name"
                )
                yield LabeledReadOnly(
                    label="Email Address",
                    value="jane.doe@example.com",
                    id="email"
                )

                # System Status
                yield Static("System Status", classes="subsection-header")
                yield LabeledReadOnly(
                    label="Application Version",
                    value="v2.5.3",
                    id="version"
                )
                yield LabeledReadOnly(
                    label="Environment",
                    value="Production",
                    id="environment"
                )
                yield LabeledReadOnly(
                    label="Last Updated",
                    value=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    id="timestamp"
                )

                # Statistics
                yield Static("Usage Statistics", classes="subsection-header")
                yield LabeledReadOnly(
                    label="Total Sessions",
                    value="1,247",
                    id="sessions"
                )
                yield LabeledReadOnly(
                    label="Active Users",
                    value="89",
                    id="active-users"
                )
                yield LabeledReadOnly(
                    label="Uptime",
                    value="45 days, 12 hours",
                    id="uptime"
                )

        yield Footer()

    def action_refresh_data(self) -> None:
        """Refresh the timestamp to show reactive updates."""
        timestamp_widget = self.query_one("#timestamp", LabeledReadOnly)
        timestamp_widget.set_value(datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
        self.notify("Data refreshed!", severity="information")

    def action_quit(self) -> None:
        """Quit the application."""
        self.exit()


if __name__ == "__main__":
    app = InstructionsReadOnlyDemo()
    app.run()
