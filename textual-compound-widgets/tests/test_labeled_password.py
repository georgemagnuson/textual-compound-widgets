"""Tests for LabeledPassword (extends Container, NOT LabeledInput)."""

import pytest
from textual.widgets import Input, Button
from textual_compound_widgets import LabeledPassword
from conftest import make_app


class TestConstruction:
    def test_defaults(self):
        widget = LabeledPassword()
        assert widget.label == "Password"
        assert widget.required is True
        assert widget.is_masked is True
        assert widget.min_strength == 2

    def test_with_kwargs(self):
        widget = LabeledPassword(
            label="Create Password", value="Secr3t!Pass", required=False,
            min_strength=3, id="new-password",
        )
        assert widget.label == "Create Password"
        assert widget.required is False
        assert widget.min_strength == 3


class TestMounting:
    @pytest.mark.asyncio
    async def test_mounts_without_error(self):
        widget = LabeledPassword(id="password")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            assert widget.border_title == "Password *"
            password_input = widget.query_one("#password-input", Input)
            assert password_input.password is True


class TestShowHideToggle:
    @pytest.mark.asyncio
    async def test_toggle_button_flips_masking(self):
        widget = LabeledPassword(id="password")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            toggle_btn = widget.query_one("#toggle-btn", Button)
            assert str(toggle_btn.label) == "Show"
            # Press the button directly rather than through pixel-based
            # click simulation (unreliable under the test harness's screen size).
            toggle_btn.press()
            await pilot.pause()
            assert widget.is_masked is False
            password_input = widget.query_one("#password-input", Input)
            assert password_input.password is False


class TestGetSetValue:
    @pytest.mark.asyncio
    async def test_set_value_updates_input(self):
        widget = LabeledPassword(id="password")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            widget.set_value("MyPass123!")
            await pilot.pause()
            password_input = widget.query_one("#password-input", Input)
            assert password_input.value == "MyPass123!"

    @pytest.mark.asyncio
    async def test_get_value_sanitized(self):
        widget = LabeledPassword(id="password")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            widget.set_value("Bad\x1b[31mPass1!")
            assert "\x1b" not in widget.get_value()

    @pytest.mark.asyncio
    async def test_get_value_unsanitized(self):
        widget = LabeledPassword(id="password")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            widget.set_value("Clean1!")
            assert widget.get_value(sanitized=False) == "Clean1!"


class TestValidation:
    @pytest.mark.asyncio
    async def test_required_empty_invalid(self):
        widget = LabeledPassword(required=True, id="password")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            assert widget.validate_content() is False
            assert widget.has_class("-invalid")

    @pytest.mark.asyncio
    async def test_optional_empty_valid(self):
        widget = LabeledPassword(required=False, id="password")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            assert widget.validate_content() is True

    @pytest.mark.asyncio
    async def test_weak_password_below_min_strength_invalid(self):
        widget = LabeledPassword(value="weak", min_strength=2, id="password")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            assert widget.validate_content() is False

    @pytest.mark.asyncio
    async def test_strong_password_meets_min_strength_valid(self):
        widget = LabeledPassword(value="Str0ng!Password", min_strength=2, id="password")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            assert widget.validate_content() is True
            assert widget.has_class("-valid")


class TestStrengthScoring:
    def test_calculate_strength_score_strong(self):
        widget = LabeledPassword()
        score = widget._calculate_strength_score("Str0ng!Password")
        assert score == 4

    def test_calculate_strength_score_weak(self):
        widget = LabeledPassword()
        score = widget._calculate_strength_score("weak")
        assert score < 4


class TestFocus:
    @pytest.mark.asyncio
    async def test_focus_accepts_scroll_visible(self):
        widget = LabeledPassword(id="password")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            widget.focus(scroll_visible=False)
            await pilot.pause()
