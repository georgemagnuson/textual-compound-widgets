#!/usr/bin/env python3
"""
simple-form-demo.py
===================
Purpose: Simple form with Name, Email, and Receive Emails switch in one row

This demo shows three widgets laid out horizontally:
- LabeledInput for Name
- LabeledInput for Email
- LabeledSwitch for Receive Emails
"""

from textual.app import App, ComposeResult
from textual.containers import Horizontal
from components import LabeledInput, LabeledSwitch


class SimpleFormApp(App):
    """Simple form with three widgets in a horizontal layout."""

    CSS_PATH = "compound_widgets.tcss"

    CSS = """
    Screen {
        align: center middle;
    }

    Horizontal {
        width: auto;
        height: auto;
        padding: 0;
        border: solid #60a5fa;
    }

    """

    def compose(self) -> ComposeResult:
        """Create the form layout."""
        with Horizontal():
            yield LabeledInput(
                label="Name",
                placeholder="Enter your name",
                id="name-input"
            )
            yield LabeledInput(
                label="Email",
                placeholder="Enter your email",
                id="email-input"
            )
            yield LabeledInput(
                label="Address",
                placeholder="Enter your address",
                id="address-input"
            )
            yield LabeledSwitch(
                label="Receive Emails",
                value=True,
                id="email-switch"
            )


if __name__ == "__main__":
    app = SimpleFormApp()
    app.run()
