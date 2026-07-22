"""Tests for LabeledEmail."""

import pytest
from textual_compound_widgets import LabeledEmail
from conftest import make_app, build_in_app


class TestConstruction:
    def test_defaults(self):
        widget = LabeledEmail()
        assert widget.label == "Email"
        assert widget._is_required is True

    @pytest.mark.asyncio
    async def test_with_kwargs(self):
        widget = await build_in_app(
            lambda: LabeledEmail(
                label="Work Email", placeholder="you@work.com", value="a@b.com",
                required=False, id="work-email",
            )
        )
        assert widget.label == "Work Email"
        assert widget.value == "a@b.com"
        assert widget._is_required is False


class TestMounting:
    @pytest.mark.asyncio
    async def test_mounts_without_error(self):
        widget = LabeledEmail(id="email")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            assert widget.border_title == "Email"


class TestValidation:
    @pytest.mark.asyncio
    async def test_empty_required_invalid(self):
        widget = LabeledEmail(required=True, id="email")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            assert widget.is_valid() is False

    @pytest.mark.asyncio
    async def test_empty_optional_valid(self):
        widget = LabeledEmail(required=False, id="email")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            assert widget.is_valid() is True

    @pytest.mark.asyncio
    async def test_valid_email_is_valid(self):
        widget = LabeledEmail(id="email")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            # Note: deliberately not using the default placeholder text
            # ("user@example.com") as the value - the widget's placeholder
            # detection heuristic treats value == placeholder as "no content".
            widget.value = "someone@test.org"
            await pilot.pause()
            assert widget.is_valid() is True

    @pytest.mark.asyncio
    async def test_invalid_email_format_is_invalid(self):
        widget = LabeledEmail(id="email")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            widget.value = "not-an-email"
            await pilot.pause()
            assert widget.is_valid() is False


class TestHelperMethods:
    @pytest.mark.asyncio
    async def test_get_domain(self):
        widget = await build_in_app(lambda: LabeledEmail(value="user@example.com"))
        assert widget.get_domain() == "example.com"

    @pytest.mark.asyncio
    async def test_get_local_part(self):
        widget = await build_in_app(lambda: LabeledEmail(value="user@example.com"))
        assert widget.get_local_part() == "user"

    @pytest.mark.asyncio
    async def test_get_domain_empty_when_no_at(self):
        widget = await build_in_app(lambda: LabeledEmail(value="notanemail"))
        assert widget.get_domain() == ""

    def test_validate_email_format_required_empty(self):
        widget = LabeledEmail(value="", required=True)
        is_valid, msg = widget.validate_email_format()
        assert is_valid is False
