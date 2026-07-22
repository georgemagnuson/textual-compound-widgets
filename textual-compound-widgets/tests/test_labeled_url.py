"""Tests for LabeledURL."""

import pytest
from textual_compound_widgets import LabeledURL
from conftest import make_app, build_in_app


class TestConstruction:
    def test_defaults(self):
        widget = LabeledURL()
        assert widget.label == "URL"
        assert widget._is_required is True
        assert widget.require_https is False

    @pytest.mark.asyncio
    async def test_with_kwargs(self):
        widget = await build_in_app(
            lambda: LabeledURL(
                label="Website", value="https://example.com", required=False,
                require_https=True, id="site",
            )
        )
        assert widget.label == "Website"
        assert widget.require_https is True


class TestMounting:
    @pytest.mark.asyncio
    async def test_mounts_without_error(self):
        widget = LabeledURL(id="site")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            assert widget.border_title == "URL"


class TestValidation:
    @pytest.mark.asyncio
    async def test_empty_required_invalid(self):
        widget = LabeledURL(required=True, id="site")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            assert widget.is_valid() is False

    @pytest.mark.asyncio
    async def test_empty_optional_valid(self):
        widget = LabeledURL(required=False, id="site")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            assert widget.is_valid() is True

    @pytest.mark.asyncio
    async def test_valid_url_is_valid(self):
        widget = LabeledURL(id="site")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            # Note: deliberately not using the default placeholder text
            # ("https://example.com") - the widget's placeholder detection
            # heuristic treats value == placeholder as "no content".
            widget.value = "https://mysite.org"
            await pilot.pause()
            assert widget.is_valid() is True

    @pytest.mark.asyncio
    async def test_invalid_url_format_is_invalid(self):
        widget = LabeledURL(id="site")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            widget.value = "not a url"
            await pilot.pause()
            assert widget.is_valid() is False

    @pytest.mark.asyncio
    async def test_require_https_rejects_http(self):
        widget = LabeledURL(require_https=True, id="site")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            widget.value = "http://example.com"
            await pilot.pause()
            assert widget.is_valid() is False

    @pytest.mark.asyncio
    async def test_require_https_accepts_https(self):
        widget = LabeledURL(require_https=True, id="site")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            widget.value = "https://mysite.org"
            await pilot.pause()
            assert widget.is_valid() is True


class TestHelperMethods:
    @pytest.mark.asyncio
    async def test_get_protocol(self):
        widget = await build_in_app(lambda: LabeledURL(value="https://example.com/path"))
        assert widget.get_protocol() == "https"

    @pytest.mark.asyncio
    async def test_get_domain(self):
        widget = await build_in_app(lambda: LabeledURL(value="https://example.com/path"))
        assert widget.get_domain() == "example.com"

    @pytest.mark.asyncio
    async def test_get_protocol_empty_when_no_scheme(self):
        widget = await build_in_app(lambda: LabeledURL(value="example.com"))
        assert widget.get_protocol() == ""
