"""Tests for LabeledReadOnly."""

import pytest
from textual.widgets import Static
from textual_compound_widgets import LabeledReadOnly
from conftest import make_app


class TestConstruction:
    def test_defaults(self):
        widget = LabeledReadOnly()
        assert widget.label == ""
        assert widget.value == ""

    def test_with_kwargs(self):
        widget = LabeledReadOnly(label="Created:", value="2025-09-23", id="created")
        assert widget.label == "Created:"
        assert widget.value == "2025-09-23"


class TestMounting:
    @pytest.mark.asyncio
    async def test_mounts_without_error(self):
        widget = LabeledReadOnly(label="Created:", value="2025-09-23", id="created")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            assert widget.border_title == "Created:"


class TestGetSetValue:
    @pytest.mark.asyncio
    async def test_set_value_updates_content(self):
        widget = LabeledReadOnly(label="Status", value="Old", id="status")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            widget.set_value("New")
            await pilot.pause()
            assert widget.value == "New"

    @pytest.mark.asyncio
    async def test_get_value_sanitized_default(self):
        widget = LabeledReadOnly(label="Status", value="Bad\x1b[31mData", id="status")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            assert "\x1b" not in widget.get_value()

    @pytest.mark.asyncio
    async def test_get_value_unsanitized(self):
        widget = LabeledReadOnly(label="Status", value="Clean", id="status")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            assert widget.get_value(sanitized=False) == "Clean"

    @pytest.mark.asyncio
    async def test_set_label(self):
        widget = LabeledReadOnly(label="Old Label", id="status")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            widget.set_label("New Label")
            await pilot.pause()
            assert widget.border_title == "New Label"


class TestRenderedContentSanitizationRegression:
    """Regression: LabeledReadOnly previously only sanitized get_value(),
    not the actual on-screen render. Setting .value with ANSI escapes /
    control characters must now result in sanitized rendered content."""

    @pytest.mark.asyncio
    async def test_initial_render_is_sanitized(self):
        malicious = "Hello\x1b[31mWorld\x00"
        widget = LabeledReadOnly(label="Status", value=malicious, id="status")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            content = widget.query_one("#content", Static)
            rendered = str(content.render())
            assert "\x1b" not in rendered
            assert "\x00" not in rendered

    @pytest.mark.asyncio
    async def test_updated_value_render_is_sanitized(self):
        widget = LabeledReadOnly(label="Status", value="Clean", id="status")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            widget.value = "Injected\x1b[2J\x1b[HText\x07"
            await pilot.pause()
            content = widget.query_one("#content", Static)
            rendered = str(content.render())
            assert "\x1b" not in rendered
            assert "\x07" not in rendered
            assert "Injected" in rendered
