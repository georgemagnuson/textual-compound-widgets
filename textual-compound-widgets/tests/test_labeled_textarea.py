"""Tests for LabeledTextArea."""

import pytest
from textual.widgets import TextArea
from textual_compound_widgets import LabeledTextArea
from conftest import make_app


class TestConstruction:
    def test_defaults(self):
        widget = LabeledTextArea()
        assert widget.label == ""
        assert widget.value == ""
        assert widget.required is False

    def test_with_kwargs(self):
        widget = LabeledTextArea(
            label="Description",
            value="Initial content",
            required=True,
            placeholder="Type here",
            id="desc",
        )
        assert widget.label == "Description"
        assert widget.value == "Initial content"
        assert widget.required is True
        assert widget.border_title == "Description *"


class TestMounting:
    @pytest.mark.asyncio
    async def test_mounts_without_error(self):
        widget = LabeledTextArea(label="Description", value="Hello", id="desc")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            textarea = widget.query_one("#textarea", TextArea)
            assert textarea.text == "Hello"


class TestGetSetValue:
    @pytest.mark.asyncio
    async def test_set_value_updates_textarea(self):
        widget = LabeledTextArea(label="Description", id="desc")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            widget.set_value("New content")
            await pilot.pause()
            textarea = widget.query_one("#textarea", TextArea)
            assert textarea.text == "New content"

    @pytest.mark.asyncio
    async def test_get_value_sanitized_default(self):
        widget = LabeledTextArea(label="Description", value="Hello\x1b[31mWorld", id="desc")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            assert "\x1b" not in widget.get_value()

    @pytest.mark.asyncio
    async def test_get_value_unsanitized(self):
        widget = LabeledTextArea(label="Description", value="Hello", id="desc")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            assert widget.get_value(sanitized=False) == "Hello"

    @pytest.mark.asyncio
    async def test_get_value_preserves_newlines(self):
        widget = LabeledTextArea(label="Description", value="Line1\nLine2", id="desc")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            assert widget.get_value() == "Line1\nLine2"


class TestValidation:
    @pytest.mark.asyncio
    async def test_required_empty_invalid(self):
        widget = LabeledTextArea(label="Description", required=True, id="desc")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            assert widget.validate_content() is False

    @pytest.mark.asyncio
    async def test_optional_empty_valid(self):
        widget = LabeledTextArea(label="Description", required=False, id="desc")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            assert widget.validate_content() is True

    @pytest.mark.asyncio
    async def test_required_with_content_valid(self):
        widget = LabeledTextArea(label="Description", required=True, value="Some text", id="desc")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            assert widget.validate_content() is True


class TestFocusRegression:
    """Regression: focus() must accept scroll_visible kwarg without error."""

    @pytest.mark.asyncio
    async def test_focus_accepts_scroll_visible(self):
        widget = LabeledTextArea(label="Description", id="desc")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            widget.focus(scroll_visible=False)
            await pilot.pause()
