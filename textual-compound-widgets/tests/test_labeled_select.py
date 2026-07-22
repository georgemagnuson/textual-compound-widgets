"""Tests for LabeledSelect."""

import pytest
from textual.widgets import Select
from textual_compound_widgets import LabeledSelect
from conftest import make_app


OPTIONS = [("United States", "US"), ("Canada", "CA"), ("United Kingdom", "UK")]


class TestConstruction:
    def test_defaults(self):
        widget = LabeledSelect()
        assert widget.label == ""

    def test_with_kwargs(self):
        widget = LabeledSelect(
            label="Country", options=OPTIONS, prompt="Choose...", id="country"
        )
        assert widget.label == "Country"
        assert widget.id == "country"

    def test_from_values_classmethod(self):
        widget = LabeledSelect.from_values(label="Letter", values=["A", "B", "C"])
        assert widget.label == "Letter"


class TestMounting:
    @pytest.mark.asyncio
    async def test_mounts_without_error(self):
        widget = LabeledSelect(label="Country", options=OPTIONS, id="country")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            assert widget.border_title == "Country"


class TestGetValue:
    @pytest.mark.asyncio
    async def test_get_value_blank_by_default(self):
        widget = LabeledSelect(label="Country", options=OPTIONS, id="country")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            assert widget.get_value() is Select.NULL

    @pytest.mark.asyncio
    async def test_get_value_with_initial_value(self):
        widget = LabeledSelect(label="Country", options=OPTIONS, value="US", id="country")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            assert widget.get_value() == "US"

    @pytest.mark.asyncio
    async def test_set_options_from_dict(self):
        widget = LabeledSelect(label="Country", options=OPTIONS, id="country")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            widget.set_options_from_dict({"FR": "France", "DE": "Germany"})
            await pilot.pause()


class TestValidation:
    @pytest.mark.asyncio
    async def test_is_valid_selection_false_when_blank(self):
        widget = LabeledSelect(label="Country", options=OPTIONS, id="country")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            assert widget.is_valid_selection() is False

    @pytest.mark.asyncio
    async def test_is_valid_selection_true_with_value(self):
        widget = LabeledSelect(label="Country", options=OPTIONS, value="US", id="country")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            assert widget.is_valid_selection() is True

    @pytest.mark.asyncio
    async def test_validate_content_required_no_selection_invalid(self):
        widget = LabeledSelect(label="Country", options=OPTIONS, id="country")
        widget.set_required(True)
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            assert widget.validate_content() is False
            assert widget.has_class("-invalid")

    @pytest.mark.asyncio
    async def test_validate_content_optional_no_selection_valid(self):
        widget = LabeledSelect(label="Country", options=OPTIONS, id="country")
        widget.set_required(False)
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            assert widget.validate_content() is True

    @pytest.mark.asyncio
    async def test_validate_content_with_selection_valid(self):
        widget = LabeledSelect(label="Country", options=OPTIONS, value="US", id="country")
        widget.set_required(True)
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            assert widget.validate_content() is True
            assert widget.has_class("-valid")
