"""Tests for LabeledLocalFileName."""

import pytest
from pathlib import Path
from textual_compound_widgets import LabeledLocalFileName
from conftest import make_app, build_in_app


class TestConstruction:
    def test_defaults(self):
        widget = LabeledLocalFileName()
        assert widget.label == "File Path"
        assert widget._is_required is True
        assert widget.check_exists is False

    @pytest.mark.asyncio
    async def test_with_kwargs(self):
        widget = await build_in_app(
            lambda: LabeledLocalFileName(
                label="Select File", value="/tmp/foo.txt", required=False,
                check_exists=True, must_be_file=True, id="file",
            )
        )
        assert widget.label == "Select File"
        assert widget.check_exists is True
        assert widget.must_be_file is True
        assert widget._is_required is False


class TestMounting:
    @pytest.mark.asyncio
    async def test_mounts_without_error(self):
        widget = LabeledLocalFileName(id="file")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            assert widget.border_title == "File Path"


class TestValidation:
    @pytest.mark.asyncio
    async def test_empty_required_invalid(self):
        widget = LabeledLocalFileName(required=True, id="file")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            assert widget.is_valid() is False

    @pytest.mark.asyncio
    async def test_empty_optional_valid(self):
        widget = LabeledLocalFileName(required=False, id="file")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            assert widget.is_valid() is True

    @pytest.mark.asyncio
    async def test_valid_path_without_existence_check(self):
        widget = LabeledLocalFileName(id="file")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            widget.value = "/some/nonexistent/path.txt"
            await pilot.pause()
            assert widget.is_valid() is True

    @pytest.mark.asyncio
    async def test_invalid_characters_invalid(self):
        widget = LabeledLocalFileName(id="file")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            widget.value = "/bad<path>.txt"
            await pilot.pause()
            assert widget.is_valid() is False

    @pytest.mark.asyncio
    async def test_check_exists_nonexistent_path_invalid(self, tmp_path):
        missing = tmp_path / "does-not-exist.txt"
        widget = LabeledLocalFileName(check_exists=True, id="file")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            widget.value = str(missing)
            await pilot.pause()
            assert widget.is_valid() is False

    @pytest.mark.asyncio
    async def test_check_exists_existing_path_valid(self, tmp_path):
        existing = tmp_path / "exists.txt"
        existing.write_text("hi")
        widget = LabeledLocalFileName(check_exists=True, id="file")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            widget.value = str(existing)
            await pilot.pause()
            assert widget.is_valid() is True

    @pytest.mark.asyncio
    async def test_must_be_file_but_is_dir_invalid(self, tmp_path):
        widget = LabeledLocalFileName(check_exists=True, must_be_file=True, id="file")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            widget.value = str(tmp_path)
            await pilot.pause()
            assert widget.is_valid() is False


class TestHelperMethods:
    @pytest.mark.asyncio
    async def test_get_path_returns_path_object(self):
        widget = await build_in_app(lambda: LabeledLocalFileName(value="/tmp/foo.txt"))
        assert isinstance(widget.get_path(), Path)

    @pytest.mark.asyncio
    async def test_get_filename(self):
        widget = await build_in_app(lambda: LabeledLocalFileName(value="/tmp/foo.txt"))
        assert widget.get_filename() == "foo.txt"

    @pytest.mark.asyncio
    async def test_get_extension(self):
        widget = await build_in_app(lambda: LabeledLocalFileName(value="/tmp/foo.txt"))
        assert widget.get_extension() == ".txt"

    @pytest.mark.asyncio
    async def test_get_parent_dir(self):
        widget = await build_in_app(lambda: LabeledLocalFileName(value="/tmp/foo.txt"))
        assert widget.get_parent_dir() == "/tmp"

    @pytest.mark.asyncio
    async def test_exists_true_for_real_path(self, tmp_path):
        existing = tmp_path / "exists.txt"
        existing.write_text("hi")
        widget = await build_in_app(lambda: LabeledLocalFileName(value=str(existing)))
        assert widget.exists() is True

    @pytest.mark.asyncio
    async def test_exists_false_for_fake_path(self):
        widget = await build_in_app(
            lambda: LabeledLocalFileName(value="/definitely/not/real/path.txt")
        )
        assert widget.exists() is False
