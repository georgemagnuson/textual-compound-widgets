"""Tests for LabeledReadOnlyArea."""

import pytest
from textual.widgets import Static
from textual_compound_widgets import LabeledReadOnlyArea
from conftest import make_app


class TestConstruction:
    def test_defaults(self):
        widget = LabeledReadOnlyArea()
        assert widget.label == ""
        assert widget.value == ""
        assert widget.min_height == 3
        assert widget.max_height == 10

    def test_with_kwargs(self):
        widget = LabeledReadOnlyArea(
            label="Instructions:",
            value="Line1\nLine2",
            min_height=2,
            max_height=5,
            id="instructions",
        )
        assert widget.label == "Instructions:"
        assert widget.min_height == 2
        assert widget.max_height == 5


class TestMounting:
    @pytest.mark.asyncio
    async def test_mounts_without_error(self):
        widget = LabeledReadOnlyArea(label="Instructions:", value="Text", id="instructions")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            assert widget.border_title == "Instructions:"


class TestGetSetValue:
    @pytest.mark.asyncio
    async def test_set_value_updates_content(self):
        widget = LabeledReadOnlyArea(label="Notes", value="Old", id="notes")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            widget.set_value("New content")
            await pilot.pause()
            assert widget.value == "New content"

    @pytest.mark.asyncio
    async def test_get_value_preserves_newlines(self):
        widget = LabeledReadOnlyArea(label="Notes", value="Line1\nLine2", id="notes")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            assert widget.get_value() == "Line1\nLine2"

    @pytest.mark.asyncio
    async def test_get_value_unsanitized(self):
        widget = LabeledReadOnlyArea(label="Notes", value="Clean", id="notes")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            assert widget.get_value(sanitized=False) == "Clean"

    @pytest.mark.asyncio
    async def test_set_heights(self):
        widget = LabeledReadOnlyArea(label="Notes", id="notes")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            widget.set_heights(1, 20)
            assert widget.min_height == 1
            assert widget.max_height == 20


class TestRenderedContentSanitizationRegression:
    """Regression: LabeledReadOnlyArea previously only sanitized get_value(),
    not the actual on-screen render."""

    @pytest.mark.asyncio
    async def test_initial_render_is_sanitized(self):
        malicious = "Line1\x1b[31mLine2\x00"
        widget = LabeledReadOnlyArea(label="Notes", value=malicious, id="notes")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            content = widget.query_one("#content", Static)
            rendered = str(content.render())
            assert "\x1b" not in rendered
            assert "\x00" not in rendered

    @pytest.mark.asyncio
    async def test_updated_value_render_is_sanitized_but_preserves_newlines(self):
        widget = LabeledReadOnlyArea(label="Notes", value="Clean", id="notes")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            widget.value = "Line1\nInjected\x1b[2J\x07Line2"
            await pilot.pause()
            content = widget.query_one("#content", Static)
            rendered = str(content.render())
            assert "\x1b" not in rendered
            assert "\x07" not in rendered
            assert "\n" in rendered
