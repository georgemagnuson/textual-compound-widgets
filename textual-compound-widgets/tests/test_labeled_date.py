"""Tests for LabeledDate (extends Widget, NOT LabeledInput)."""

import pytest
from datetime import date
from textual.widgets import Input
from textual_compound_widgets import LabeledDate
from conftest import make_app


class TestConstruction:
    def test_defaults(self):
        widget = LabeledDate(label="Birth Date")
        assert widget.label == "Birth Date"
        assert widget.required is False
        assert widget.placeholder == "YYYY-MM-DD"

    def test_with_kwargs(self):
        widget = LabeledDate(
            label="Event Date", value="2025-06-01", required=True,
            min_date="2025-01-01", max_date="2025-12-31", id="event",
        )
        assert widget.value == "2025-06-01"
        assert widget.required is True
        assert widget.min_date == date(2025, 1, 1)
        assert widget.max_date == date(2025, 12, 31)


class TestMounting:
    @pytest.mark.asyncio
    async def test_mounts_without_error(self):
        widget = LabeledDate(label="Birth Date", id="birth")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            assert widget.border_title == "Birth Date"
            input_widget = widget.query_one(Input)
            assert input_widget is not None


class TestGetSetDate:
    @pytest.mark.asyncio
    async def test_set_date_with_string(self):
        widget = LabeledDate(label="Event", id="event")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            widget.set_date("2025-06-15")
            await pilot.pause()
            assert widget.value == "2025-06-15"

    @pytest.mark.asyncio
    async def test_set_date_with_date_object(self):
        widget = LabeledDate(label="Event", id="event")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            widget.set_date(date(2025, 6, 15))
            await pilot.pause()
            assert widget.value == "2025-06-15"

    @pytest.mark.asyncio
    async def test_get_date_returns_date_object(self):
        widget = LabeledDate(label="Event", value="2025-06-15", id="event")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            assert widget.get_date() == date(2025, 6, 15)

    @pytest.mark.asyncio
    async def test_clear(self):
        widget = LabeledDate(label="Event", value="2025-06-15", id="event")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            widget.clear()
            await pilot.pause()
            assert widget.value == ""


class TestGetValueSanitization:
    @pytest.mark.asyncio
    async def test_get_value_sanitized(self):
        widget = LabeledDate(label="Event", id="event")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            widget.value = "2025\x1b[31m-06-15"
            assert "\x1b" not in widget.get_value()

    @pytest.mark.asyncio
    async def test_get_value_unsanitized(self):
        widget = LabeledDate(label="Event", value="2025-06-15", id="event")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            assert widget.get_value(sanitized=False) == "2025-06-15"


class TestValidation:
    @pytest.mark.asyncio
    async def test_required_empty_invalid(self):
        widget = LabeledDate(label="Event", required=True, id="event")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            assert widget.validate_content() is False

    @pytest.mark.asyncio
    async def test_optional_empty_valid(self):
        widget = LabeledDate(label="Event", required=False, id="event")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            assert widget.validate_content() is True

    @pytest.mark.asyncio
    async def test_valid_iso_date_valid(self):
        widget = LabeledDate(label="Event", value="2025-06-15", id="event")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            assert widget.validate_content() is True

    @pytest.mark.asyncio
    async def test_invalid_date_format_invalid(self):
        widget = LabeledDate(label="Event", value="not-a-date", id="event")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            assert widget.validate_content() is False

    @pytest.mark.asyncio
    async def test_min_max_date_range(self):
        widget = LabeledDate(
            label="Event", value="2025-06-15",
            min_date="2025-01-01", max_date="2025-03-01", id="event",
        )
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            assert widget.validate_content() is False

    @pytest.mark.asyncio
    async def test_custom_validator(self):
        widget = LabeledDate(label="Event", value="2025-06-15", id="event")

        def always_invalid(value):
            return False, "Nope"

        widget.set_custom_validator(always_invalid)
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            assert widget.validate_content() is False


class TestFocusRegression:
    """Regression: LabeledDate.focus() previously did not accept a
    scroll_visible keyword argument, causing a TypeError."""

    @pytest.mark.asyncio
    async def test_focus_accepts_scroll_visible_kwarg(self):
        widget = LabeledDate(label="Event", id="event")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            widget.focus(scroll_visible=False)
            await pilot.pause()

    @pytest.mark.asyncio
    async def test_focus_default_scroll_visible(self):
        widget = LabeledDate(label="Event", id="event")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            widget.focus()
            await pilot.pause()
