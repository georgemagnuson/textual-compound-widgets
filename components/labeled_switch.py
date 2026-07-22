#!/usr/bin/env python3
"""
labeled_switch.py
=================
Generated: 2025-09-24.1256
Purpose: Individual LabeledSwitch and LabeledGroupSwitch widgets

This module provides two distinct switch widgets:
1. LabeledSwitch: Individual switch with label in border title
2. LabeledGroupSwitch: Container for multiple switches with group layout

LAYOUTS:
- LabeledSwitch (Individual):
  ┌─ Email Notifications ─┐
  │     [■━━━━━━━━○]       │
  └───────────────────────┘

- LabeledGroupSwitch (Multiple):
  ┌─ Notifications ───────────────────────────┐
  │  [■━━━━━━━━○] Email Notifications         │
  │  [━━━━━━━━━○] Marketing Updates           │
  └───────────────────────────────────────────┘

USAGE:
    from components.labeled_switch import LabeledSwitch, LabeledGroupSwitch
    
    # Individual switch
    yield LabeledSwitch("Dark Mode", value=True, id="dark-mode")
    
    # Grouped switches
    yield LabeledGroupSwitch("Notification Settings", [
        ("Email Notifications", True, "email-notif"),
        ("Marketing Updates", False, "marketing"),
    ])
"""

from textual.widgets import Switch, Static
from textual.containers import Horizontal, Vertical
from textual.reactive import reactive
from textual import on
from textual.css.query import NoMatches
from textual.message import Message
from typing import List, Tuple, Optional


class LabeledSwitch(Horizontal):
    """
    Individual switch with label as border title.
    
    Layout: Label in border title, switch centered in box.
    """
    
    # Reactive attributes
    label = reactive("")
    value = reactive(False)
    
    def __init__(
        self,
        label: str = "",
        value: bool = False,
        name: str | None = None,
        id: str | None = None,
        classes: str | None = None,
        disabled: bool = False,
    ):
        """
        Initialize individual switch with border title.
        
        Args:
            label: Text for border title
            value: Initial switch state
            name: Widget name
            id: Widget ID
            classes: CSS classes
            disabled: Whether disabled
        """
        super().__init__(
            name=name,
            id=id,
            classes=classes,
            disabled=disabled,
        )
        
        self.label = label
        self.value = value
        
        # Set border title
        if label:
            self.border_title = label
    
    def compose(self):
        """Create just the switch - label is in border title."""
        yield Switch(value=self.value, id="switch")
    
    def on_mount(self) -> None:
        """Set up switch after mounting."""
        switch = self.query_one("#switch", Switch)
        switch.value = self.value
    
    def watch_label(self, new_label: str) -> None:
        """Update border title when label changes."""
        self.border_title = new_label
    
    def watch_value(self, new_value: bool) -> None:
        """Update switch value when it changes."""
        try:
            switch = self.query_one("#switch", Switch)
            if switch.value != new_value:
                switch.value = new_value
        except:
            pass

    def get_value(self) -> bool:
        """Get the current switch value."""
        return self.value

    def set_value(self, value: bool) -> None:
        """Set the switch value."""
        self.value = value

    @on(Switch.Changed)
    def _on_switch_changed(self, event: Switch.Changed) -> None:
        """Handle switch value changes."""
        event.stop()
        self.value = event.value
        self.post_message(self.Changed(self, event.value))
    
    class Changed(Message):
        """Posted when switch value changes."""
        
        def __init__(self, labeled_switch: "LabeledSwitch", value: bool) -> None:
            super().__init__()
            self.labeled_switch = labeled_switch
            self.value = value


class SwitchRow(Horizontal):
    """Individual switch row within a LabeledGroupSwitch."""
    
    def __init__(
        self,
        label: str,
        value: bool = False,
        switch_id: str | None = None,
    ):
        super().__init__(id=switch_id)
        self.label = label
        self.value = value
        self.switch_id = switch_id or f"switch-{id(self)}"
        # The inner Switch needs its own id distinct from this row's id
        # (the row itself is mounted with id=switch_id), otherwise
        # query_one(f"#{switch_id}") is ambiguous between the row and its child.
        self._control_id = f"{self.switch_id}-control"

    def compose(self):
        """Create switch on left, label on right."""
        yield Switch(value=self.value, id=self._control_id)
        yield Static(self.label, id="label")

    def on_mount(self) -> None:
        """Set up switch value."""
        switch = self.query_one(f"#{self._control_id}", Switch)
        switch.value = self.value


class LabeledGroupSwitch(Vertical):
    """
    Container for multiple switches with group title.
    
    Layout: Group title in border, switches in vertical layout with
    switch-left, label-right pattern.
    """
    
    # Reactive attributes
    group_title = reactive("")
    switches = reactive([])
    
    def __init__(
        self,
        group_title: str = "",
        switches: List[Tuple[str, bool, Optional[str]]] = None,
        name: str | None = None,
        id: str | None = None,
        classes: str | None = None,
        disabled: bool = False,
    ):
        """
        Initialize group switch container.
        
        Args:
            group_title: Title for the group border
            switches: List of (label, value, id) tuples for switches
            name: Widget name
            id: Widget ID
            classes: CSS classes
            disabled: Whether disabled
        """
        super().__init__(
            name=name,
            id=id,
            classes=classes,
            disabled=disabled,
        )
        
        self.group_title = group_title
        self.switches = switches or []
        
        # Set border title
        if group_title:
            self.border_title = group_title
    
    def compose(self):
        """Create switch rows for each switch."""
        for label, value, switch_id in self.switches:
            yield SwitchRow(label, value, switch_id)
    
    def watch_group_title(self, new_title: str) -> None:
        """Update border title when group title changes."""
        self.border_title = new_title
    
    def add_switch(self, label: str, value: bool = False, switch_id: str | None = None) -> None:
        """Add a new switch to the group."""
        new_switch = (label, value, switch_id)
        self.switches = self.switches + [new_switch]
        # Mount the new switch row
        self.mount(SwitchRow(label, value, switch_id))
    
    def get_switch_value(self, switch_id: str) -> bool:
        """Get the value of a specific switch."""
        try:
            switch = self.query_one(f"#{switch_id}-control", Switch)
            return switch.value
        except NoMatches:
            return False

    def set_switch_value(self, switch_id: str, value: bool) -> None:
        """Set the value of a specific switch."""
        try:
            switch = self.query_one(f"#{switch_id}-control", Switch)
            switch.value = value
        except NoMatches:
            pass
    
    def get_all_values(self) -> dict:
        """Get values of all switches as a dictionary."""
        values = {}
        for label, _, switch_id in self.switches:
            if switch_id:
                values[switch_id] = self.get_switch_value(switch_id)
        return values
    
    @on(Switch.Changed)
    def _on_switch_changed(self, event: Switch.Changed) -> None:
        """Handle switch changes within the group."""
        event.stop()
        # Find which switch changed
        switch_element = event.switch
        switch_id = switch_element.id
        self.post_message(self.SwitchChanged(self, switch_id, event.value))
    
    class SwitchChanged(Message):
        """Posted when any switch in the group changes."""
        
        def __init__(self, group_switch: "LabeledGroupSwitch", switch_id: str, value: bool) -> None:
            super().__init__()
            self.group_switch = group_switch
            self.switch_id = switch_id
            self.value = value
