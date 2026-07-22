"""
conftest.py
===========
Shared pytest fixtures/helpers for the textual_compound_widgets test suite.

Provides a minimal Textual App harness so widgets can be mounted and their
on_mount/compose/watcher lifecycle exercised under a real running App.
"""

from textual.app import App, ComposeResult


class WidgetHarness(App):
    """Minimal App that mounts a single widget for testing."""

    # Disable Textual's default "focus the first focusable widget on start"
    # behavior so widget focus/blur state in tests is deterministic and only
    # changes when a test explicitly focuses/blurs the widget.
    AUTO_FOCUS = None

    def __init__(self, widget):
        super().__init__()
        self._widget = widget

    def compose(self) -> ComposeResult:
        yield self._widget


def make_app(widget) -> WidgetHarness:
    """Create a WidgetHarness App wrapping the given widget."""
    return WidgetHarness(widget)


class _BareApp(App):
    """An App with no widgets, used only to provide an active-app context."""

    def compose(self) -> ComposeResult:
        yield from ()


async def build_in_app(factory):
    """
    Construct a widget via `factory()` while an active Textual App context
    exists, then return the (unmounted) widget.

    Several stock Textual widgets (e.g. Input) touch `self.app` inside their
    reactive watchers as soon as a non-default `value` is set - even during
    __init__ - which raises NoActiveAppError if constructed with no running
    App. Wrapping construction in a running app's context avoids this.
    """
    app = _BareApp()
    async with app.run_test():
        return factory()
