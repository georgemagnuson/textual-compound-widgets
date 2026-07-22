"""Tests for LabeledAge."""

import pytest
from textual_compound_widgets import LabeledAge
from conftest import make_app, build_in_app


class TestConstruction:
    def test_defaults(self):
        widget = LabeledAge()
        assert widget.label == "Age"
        assert widget.min_age == 13
        assert widget.max_age == 120
        assert widget._is_required is True

    @pytest.mark.asyncio
    async def test_with_kwargs(self):
        widget = await build_in_app(
            lambda: LabeledAge(
                label="Your Age", value="25", required=False, min_age=18, max_age=100, id="age"
            )
        )
        assert widget.min_age == 18
        assert widget.max_age == 100
        assert widget._is_required is False


class TestMounting:
    @pytest.mark.asyncio
    async def test_mounts_without_error(self):
        widget = LabeledAge(id="age")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            assert widget.border_title == "Age"


class TestValidation:
    @pytest.mark.asyncio
    async def test_empty_required_invalid(self):
        widget = LabeledAge(required=True, id="age")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            assert widget.is_valid() is False

    @pytest.mark.asyncio
    async def test_empty_optional_valid(self):
        widget = LabeledAge(required=False, id="age")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            assert widget.is_valid() is True

    @pytest.mark.asyncio
    async def test_valid_age_is_valid(self):
        widget = LabeledAge(id="age")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            widget.value = "30"
            await pilot.pause()
            assert widget.is_valid() is True

    @pytest.mark.asyncio
    async def test_below_min_age_invalid(self):
        widget = LabeledAge(min_age=13, max_age=120, id="age")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            widget.value = "10"
            await pilot.pause()
            assert widget.is_valid() is False

    @pytest.mark.asyncio
    async def test_above_max_age_invalid(self):
        widget = LabeledAge(min_age=13, max_age=120, id="age")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            widget.value = "150"
            await pilot.pause()
            assert widget.is_valid() is False

    @pytest.mark.asyncio
    async def test_non_numeric_invalid(self):
        widget = LabeledAge(id="age")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            widget.value = "abc"
            await pilot.pause()
            assert widget.is_valid() is False


class TestHelperMethods:
    @pytest.mark.asyncio
    async def test_get_age_int(self):
        widget = await build_in_app(lambda: LabeledAge(value="42"))
        assert widget.get_age_int() == 42

    @pytest.mark.asyncio
    async def test_get_age_int_invalid_returns_none(self):
        widget = await build_in_app(lambda: LabeledAge(value="abc"))
        assert widget.get_age_int() is None

    @pytest.mark.asyncio
    async def test_is_adult_true(self):
        widget = await build_in_app(lambda: LabeledAge(value="20"))
        assert widget.is_adult(adult_age=18) is True

    @pytest.mark.asyncio
    async def test_is_adult_false(self):
        widget = await build_in_app(lambda: LabeledAge(value="15"))
        assert widget.is_adult(adult_age=18) is False

    @pytest.mark.asyncio
    async def test_is_coppa_compliant(self):
        widget = await build_in_app(lambda: LabeledAge(value="13"))
        assert widget.is_coppa_compliant() is True
        widget2 = await build_in_app(lambda: LabeledAge(value="10"))
        assert widget2.is_coppa_compliant() is False
