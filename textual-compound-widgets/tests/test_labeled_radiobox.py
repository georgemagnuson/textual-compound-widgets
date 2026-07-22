"""Tests for LabeledRadioBox."""

import pytest
from textual_compound_widgets import LabeledRadioBox
from conftest import make_app

OPTIONS = [("credit", "Credit Card"), ("paypal", "PayPal"), ("bank", "Bank Transfer")]


class TestConstruction:
    def test_defaults(self):
        widget = LabeledRadioBox()
        assert widget.label == ""
        assert widget.required is False

    def test_with_kwargs(self):
        widget = LabeledRadioBox(
            label="Payment Method", options=OPTIONS, value="paypal", required=True, id="payment"
        )
        assert widget.label == "Payment Method"
        assert widget.value == "paypal"
        assert widget.required is True
        assert widget.border_title == "Payment Method *"


class TestMounting:
    @pytest.mark.asyncio
    async def test_mounts_without_error(self):
        widget = LabeledRadioBox(label="Payment Method", options=OPTIONS, value="paypal", id="payment")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            assert widget.border_title == "Payment Method"


class TestGetSetValue:
    @pytest.mark.asyncio
    async def test_get_value_initial_selection(self):
        widget = LabeledRadioBox(label="Payment", options=OPTIONS, value="paypal", id="payment")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            assert widget.get_value() == "paypal"

    @pytest.mark.asyncio
    async def test_set_value(self):
        widget = LabeledRadioBox(label="Payment", options=OPTIONS, id="payment")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            widget.set_value("bank")
            await pilot.pause()
            assert widget.value == "bank"

    @pytest.mark.asyncio
    async def test_get_label(self):
        widget = LabeledRadioBox(label="Payment", options=OPTIONS, value="paypal", id="payment")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            assert widget.get_label() == "PayPal"

    @pytest.mark.asyncio
    async def test_clear_selection(self):
        widget = LabeledRadioBox(label="Payment", options=OPTIONS, value="paypal", id="payment")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            widget.clear_selection()
            await pilot.pause()
            assert widget.value == ""


class TestValidation:
    @pytest.mark.asyncio
    async def test_required_no_selection_invalid(self):
        widget = LabeledRadioBox(label="Payment", options=OPTIONS, required=True, id="payment")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            assert widget.validate_content() is False

    @pytest.mark.asyncio
    async def test_optional_no_selection_valid(self):
        widget = LabeledRadioBox(label="Payment", options=OPTIONS, required=False, id="payment")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            assert widget.validate_content() is True

    @pytest.mark.asyncio
    async def test_required_with_selection_valid(self):
        widget = LabeledRadioBox(
            label="Payment", options=OPTIONS, value="paypal", required=True, id="payment"
        )
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            assert widget.validate_content() is True


class TestSanitization:
    @pytest.mark.asyncio
    async def test_get_value_sanitized_vs_unsanitized(self):
        widget = LabeledRadioBox(label="Payment", options=OPTIONS, value="paypal", id="payment")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            assert widget.get_value() == widget.get_value(sanitized=False)


class TestFocus:
    @pytest.mark.asyncio
    async def test_focus_accepts_scroll_visible(self):
        widget = LabeledRadioBox(label="Payment", options=OPTIONS, id="payment")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            widget.focus(scroll_visible=False)
            await pilot.pause()
