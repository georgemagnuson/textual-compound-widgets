#!/usr/bin/env python3
"""
02-test-simple.py  
==================
Testing to isolate the widget rendering issue
"""

from textual.app import App, ComposeResult
from textual.containers import Horizontal, Vertical
from textual.widgets import Button, Header, Footer, Static
from textual import on

class SimpleTest(App):
    TITLE = "Simple Test"
    
    def compose(self) -> ComposeResult:
        yield Header()
        
        with Vertical():
            yield Static("Field 1: This should show")
            yield Static("Field 2: This should also show") 
            yield Static("Field 3: And this too")
            
            with Horizontal():
                yield Button("Test Button", id="test-btn")
        
        yield Footer()

if __name__ == "__main__":
    app = SimpleTest()
    app.run()
