"""Tests for LabeledCheckBoxInline."""

import pytest
from textual.widgets import Checkbox
from textual_compound_widgets import LabeledCheckBoxInline
from conftest import make_app


class TestConstruction:
    def test_defaults(self):
        widget = LabeledCheckBoxInline()
        assert widget.label == ""
        assert widget.value is False
        assert widget.required is False

    def test_with_kwargs(self):
        widget = LabeledCheckBoxInline(
            label="Accept Terms", value=True, required=True, id="terms"
        )
        assert widget.label == "Accept Terms"
        assert widget.value is True
        assert widget.required is True


class TestMounting:
    @pytest.mark.asyncio
    async def test_mounts_without_error(self):
        widget = LabeledCheckBoxInline(label="Accept Terms", value=True, id="terms")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            checkbox = widget.query_one("#checkbox", Checkbox)
            assert checkbox.value is True

    @pytest.mark.asyncio
    async def test_required_label_gets_asterisk(self):
        widget = LabeledCheckBoxInline(label="Accept Terms", required=True, id="terms")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            checkbox = widget.query_one("#checkbox", Checkbox)
            assert "*" in str(checkbox.label)


class TestGetSetValue:
    @pytest.mark.asyncio
    async def test_get_value(self):
        widget = LabeledCheckBoxInline(label="Terms", value=True, id="terms")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            assert widget.get_value() is True

    @pytest.mark.asyncio
    async def test_set_value(self):
        widget = LabeledCheckBoxInline(label="Terms", value=False, id="terms")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            widget.set_value(True)
            await pilot.pause()
            assert widget.get_value() is True

    @pytest.mark.asyncio
    async def test_toggle(self):
        widget = LabeledCheckBoxInline(label="Terms", value=False, id="terms")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            widget.toggle()
            await pilot.pause()
            assert widget.get_value() is True

    @pytest.mark.asyncio
    async def test_check_and_uncheck(self):
        widget = LabeledCheckBoxInline(label="Terms", id="terms")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            widget.check()
            await pilot.pause()
            assert widget.is_checked() is True
            widget.uncheck()
            await pilot.pause()
            assert widget.is_checked() is False


class TestValidation:
    @pytest.mark.asyncio
    async def test_required_unchecked_invalid(self):
        widget = LabeledCheckBoxInline(label="Terms", required=True, value=False, id="terms")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            assert widget.validate_content() is False

    @pytest.mark.asyncio
    async def test_required_checked_valid(self):
        widget = LabeledCheckBoxInline(label="Terms", required=True, value=True, id="terms")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            assert widget.validate_content() is True

    @pytest.mark.asyncio
    async def test_optional_unchecked_valid(self):
        widget = LabeledCheckBoxInline(label="Terms", required=False, value=False, id="terms")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            assert widget.validate_content() is True


class TestFocus:
    @pytest.mark.asyncio
    async def test_focus_accepts_scroll_visible(self):
        widget = LabeledCheckBoxInline(label="Terms", id="terms")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            widget.focus(scroll_visible=False)
            await pilot.pause()
