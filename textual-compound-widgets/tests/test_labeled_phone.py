"""Tests for LabeledPhone."""

import pytest
from textual_compound_widgets import LabeledPhone
from conftest import make_app, build_in_app


class TestConstruction:
    def test_defaults(self):
        widget = LabeledPhone()
        assert widget.label == "Phone Number"
        assert widget._is_required is True

    @pytest.mark.asyncio
    async def test_with_kwargs(self):
        widget = await build_in_app(
            lambda: LabeledPhone(
                label="Mobile", value="5551234567", required=False, id="mobile"
            )
        )
        assert widget.label == "Mobile"
        assert widget.value == "5551234567"
        assert widget._is_required is False


class TestMounting:
    @pytest.mark.asyncio
    async def test_mounts_without_error(self):
        widget = LabeledPhone(id="phone")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            assert widget.border_title == "Phone Number"


class TestValidation:
    @pytest.mark.asyncio
    async def test_empty_required_invalid(self):
        widget = LabeledPhone(required=True, id="phone")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            assert widget.is_valid() is False

    @pytest.mark.asyncio
    async def test_empty_optional_valid(self):
        widget = LabeledPhone(required=False, id="phone")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            assert widget.is_valid() is True

    @pytest.mark.asyncio
    async def test_valid_phone_is_valid(self):
        widget = LabeledPhone(id="phone")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            # Note: deliberately not using the default placeholder text
            # ("(555) 123-4567") - the widget's placeholder detection
            # heuristic treats value == placeholder as "no content".
            widget.value = "(555) 999-0000"
            await pilot.pause()
            assert widget.is_valid() is True

    @pytest.mark.asyncio
    async def test_invalid_phone_format_is_invalid(self):
        widget = LabeledPhone(id="phone")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            widget.value = "123"
            await pilot.pause()
            assert widget.is_valid() is False


class TestHelperMethods:
    @pytest.mark.asyncio
    async def test_get_digits_only(self):
        widget = await build_in_app(lambda: LabeledPhone(value="(555) 123-4567"))
        assert widget.get_digits_only() == "5551234567"

    @pytest.mark.asyncio
    async def test_format_us_phone_10_digits(self):
        widget = await build_in_app(lambda: LabeledPhone(value="5551234567"))
        assert widget.format_us_phone() == "(555) 123-4567"

    @pytest.mark.asyncio
    async def test_format_us_phone_11_digits_with_country_code(self):
        widget = await build_in_app(lambda: LabeledPhone(value="15551234567"))
        assert widget.format_us_phone() == "+1 (555) 123-4567"

    @pytest.mark.asyncio
    async def test_format_us_phone_invalid_length_returns_original(self):
        widget = await build_in_app(lambda: LabeledPhone(value="12345"))
        assert widget.format_us_phone() == "12345"
