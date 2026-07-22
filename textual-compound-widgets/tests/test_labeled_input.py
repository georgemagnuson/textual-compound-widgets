"""Tests for LabeledInput."""

import pytest
from textual_compound_widgets import LabeledInput
from conftest import make_app, build_in_app


class TestConstruction:
    def test_defaults(self):
        widget = LabeledInput()
        assert widget.label == ""
        assert widget.value == ""
        assert widget._is_required is True
        assert widget._has_been_focused is False

    @pytest.mark.asyncio
    async def test_with_kwargs(self):
        widget = await build_in_app(
            lambda: LabeledInput(
                label="Name",
                placeholder="Enter name",
                value="George",
                max_length=50,
                id="name-field",
            )
        )
        assert widget.label == "Name"
        assert widget.value == "George"
        assert widget.placeholder == "Enter name"
        assert widget.id == "name-field"


class TestMounting:
    @pytest.mark.asyncio
    async def test_mounts_without_error(self):
        widget = LabeledInput(label="Name", id="name")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            assert widget.border_title == "Name"


class TestValidationStateMachine:
    @pytest.mark.asyncio
    async def test_empty_required_is_invalid(self):
        widget = LabeledInput(label="Name", id="name")
        widget.set_required(True)
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            assert widget.is_valid() is False

    @pytest.mark.asyncio
    async def test_empty_optional_is_valid(self):
        widget = LabeledInput(label="Name", id="name")
        widget.set_required(False)
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            assert widget.is_valid() is True

    @pytest.mark.asyncio
    async def test_valid_content_is_valid(self):
        widget = LabeledInput(label="Name", id="name")
        widget.set_required(True)
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            widget.value = "George"
            await pilot.pause()
            assert widget.is_valid() is True

    @pytest.mark.asyncio
    async def test_force_validate_sets_neutral_state(self):
        widget = LabeledInput(label="Name", id="name")
        widget.set_required(True)
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            result = widget.force_validate()
            assert result is False
            assert widget.has_class("-invalid")

    @pytest.mark.asyncio
    async def test_neutral_state_before_focus(self):
        widget = LabeledInput(label="Name", id="name")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            assert widget.is_in_neutral_state() is True

    @pytest.mark.asyncio
    async def test_reset_to_neutral(self):
        widget = LabeledInput(label="Name", id="name")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            widget._has_been_focused = True
            widget.reset_to_neutral()
            assert widget.is_in_neutral_state() is True

    @pytest.mark.asyncio
    async def test_clear_and_reset(self):
        widget = LabeledInput(label="Name", id="name")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            widget.value = "George"
            await pilot.pause()
            widget.clear_and_reset()
            assert widget.value == ""
            assert widget.is_in_neutral_state() is True


class TestCustomValidator:
    @pytest.mark.asyncio
    async def test_custom_validator_used(self):
        widget = LabeledInput(label="Field", id="f")

        def validator(value):
            return (value == "good", "Must be 'good'")

        widget.set_custom_validator(validator)
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            widget.value = "bad"
            await pilot.pause()
            assert widget.is_valid() is False
            widget.value = "good"
            assert widget.is_valid() is True


class TestPlaceholderDetection:
    @pytest.mark.asyncio
    async def test_empty_value_is_showing_placeholder(self):
        widget = LabeledInput(label="Email", placeholder="user@example.com")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            assert widget.is_showing_placeholder() is True
            assert widget.has_actual_user_content() is False

    @pytest.mark.asyncio
    async def test_value_matching_placeholder_text_is_real_content_regression(self):
        """Regression: a value that happens to exactly match the placeholder
        text (e.g. the user actually types "user@example.com" into a field
        whose placeholder is that literal string) must be treated as real
        user content, not as "still showing the placeholder"."""
        widget = LabeledInput(label="Email", placeholder="user@example.com")
        widget.set_required(True)
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            widget.value = "user@example.com"
            await pilot.pause()
            assert widget.is_showing_placeholder() is False
            assert widget.has_actual_user_content() is True
            assert widget.is_valid() is True


class TestGetValueSanitization:
    @pytest.mark.asyncio
    async def test_get_value_sanitized_default(self):
        widget = LabeledInput(label="Field")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            widget.value = "Hello World"
            assert widget.get_value() == "Hello World"

    @pytest.mark.asyncio
    async def test_get_value_unsanitized(self):
        widget = LabeledInput(label="Field")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            widget.value = "Hello World"
            assert widget.get_value(sanitized=False) == "Hello World"

    @pytest.mark.asyncio
    async def test_value_sanitized_on_write_regression(self):
        """Regression: LabeledInput.value is sanitized on write via
        validate_value(), not only inside get_value()."""
        widget = LabeledInput(label="Field")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            widget.value = "Hello\x1b[31mWorld\x00"
            assert "\x1b" not in widget.value
            assert "\x00" not in widget.value
            assert widget.value == "HelloWorld"

    @pytest.mark.asyncio
    async def test_value_sanitized_on_write_control_chars(self):
        widget = LabeledInput(label="Field")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            widget.value = "A\nB\tC"
            # sanitize_for_input_widget strips newlines/tabs (strict input sanitization)
            assert "\n" not in widget.value
            assert "\t" not in widget.value
