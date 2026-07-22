"""Tests for LabeledSwitch, LabeledGroupSwitch, and SwitchRow."""

import pytest
from textual.widgets import Switch
from textual_compound_widgets import LabeledSwitch, LabeledGroupSwitch, SwitchRow
from conftest import make_app


class TestLabeledSwitchConstruction:
    def test_defaults(self):
        widget = LabeledSwitch()
        assert widget.label == ""
        assert widget.value is False

    def test_with_kwargs(self):
        widget = LabeledSwitch(label="Dark Mode", value=True, id="dark-mode")
        assert widget.label == "Dark Mode"
        assert widget.value is True
        assert widget.id == "dark-mode"


class TestLabeledSwitchMounting:
    @pytest.mark.asyncio
    async def test_mounts_without_error(self):
        widget = LabeledSwitch(label="Dark Mode", value=True, id="dark-mode")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            assert widget.border_title == "Dark Mode"
            inner_switch = widget.query_one("#switch", Switch)
            assert inner_switch.value is True


class TestLabeledSwitchGetSetValue:
    """Regression: get_value()/set_value() were missing, now present."""

    @pytest.mark.asyncio
    async def test_get_value(self):
        widget = LabeledSwitch(label="Notify", value=True, id="notify")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            assert widget.get_value() is True

    @pytest.mark.asyncio
    async def test_set_value(self):
        widget = LabeledSwitch(label="Notify", value=False, id="notify")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            widget.set_value(True)
            await pilot.pause()
            assert widget.get_value() is True
            inner_switch = widget.query_one("#switch", Switch)
            assert inner_switch.value is True

    def test_get_set_value_without_mount(self):
        widget = LabeledSwitch(label="Notify", value=False)
        widget.set_value(True)
        assert widget.get_value() is True


class TestSwitchRowIdSuffix:
    def test_control_id_has_suffix(self):
        row = SwitchRow("Email", value=True, switch_id="email-notif")
        assert row._control_id == "email-notif-control"


class TestLabeledGroupSwitch:
    def test_defaults(self):
        widget = LabeledGroupSwitch()
        assert widget.group_title == ""
        assert widget.switches == []

    def test_with_kwargs(self):
        widget = LabeledGroupSwitch(
            group_title="Notifications",
            switches=[("Email", True, "email"), ("SMS", False, "sms")],
            id="notif-group",
        )
        assert widget.group_title == "Notifications"
        assert len(widget.switches) == 2

    @pytest.mark.asyncio
    async def test_mounts_without_error(self):
        widget = LabeledGroupSwitch(
            group_title="Notifications",
            switches=[("Email", True, "email"), ("SMS", False, "sms")],
            id="notif-group",
        )
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            assert widget.border_title == "Notifications"

    @pytest.mark.asyncio
    async def test_get_switch_value_regression(self):
        """Regression: get_switch_value()/set_switch_value() previously
        silently broken due to id collision between SwitchRow and its
        child Switch. Now fixed with a '-control' suffix id."""
        widget = LabeledGroupSwitch(
            group_title="Notifications",
            switches=[("Email", True, "email"), ("SMS", False, "sms")],
            id="notif-group",
        )
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            assert widget.get_switch_value("email") is True
            assert widget.get_switch_value("sms") is False

    @pytest.mark.asyncio
    async def test_set_switch_value_regression(self):
        widget = LabeledGroupSwitch(
            group_title="Notifications",
            switches=[("Email", True, "email"), ("SMS", False, "sms")],
            id="notif-group",
        )
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            widget.set_switch_value("sms", True)
            await pilot.pause()
            assert widget.get_switch_value("sms") is True

    @pytest.mark.asyncio
    async def test_get_switch_value_unknown_id_returns_false(self):
        widget = LabeledGroupSwitch(
            group_title="Notifications",
            switches=[("Email", True, "email")],
            id="notif-group",
        )
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            assert widget.get_switch_value("does-not-exist") is False

    @pytest.mark.asyncio
    async def test_get_all_values(self):
        widget = LabeledGroupSwitch(
            group_title="Notifications",
            switches=[("Email", True, "email"), ("SMS", False, "sms")],
            id="notif-group",
        )
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            values = widget.get_all_values()
            assert values == {"email": True, "sms": False}

    @pytest.mark.asyncio
    async def test_add_switch(self):
        widget = LabeledGroupSwitch(group_title="Notifications", switches=[], id="notif-group")
        app = make_app(widget)
        async with app.run_test() as pilot:
            await pilot.pause()
            widget.add_switch("Push", value=True, switch_id="push")
            await pilot.pause()
            assert widget.get_switch_value("push") is True
