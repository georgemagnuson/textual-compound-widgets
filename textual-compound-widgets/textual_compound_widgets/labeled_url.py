#!/usr/bin/env python3
"""
labeled_url.py
==============
Generated: 2025-10-02
Purpose: LabeledURL widget with integrated URL validation

This module provides a URL input widget that extends LabeledInput with
built-in URL validation using the validate_url module.

KEY FEATURES:
- URL format validation (protocol, domain, path)
- HTTPS requirement option
- Auto-sanitization on get_value()
- Visual validation feedback (red/green borders)
- Consistent embedded label design

USAGE:
    from components import LabeledURL

    # Simple URL field
    url = LabeledURL(
        label="Website",
        placeholder="https://example.com",
        id="website"
    )

    # Required URL field with HTTPS enforcement
    url = LabeledURL(
        label="Secure URL",
        placeholder="https://...",
        required=True,
        require_https=True,
        id="secure-url"
    )
"""

from .labeled_input import LabeledInput
from .validation import validate_url


class LabeledURL(LabeledInput):
    """
    A URL input widget with integrated validation.

    This widget extends LabeledInput to provide automatic URL validation
    using the validate_url module. It validates protocol, domain, and path.
    """

    def __init__(
        self,
        label: str = "URL",
        placeholder: str = "https://example.com",
        value: str = "",
        required: bool = True,
        require_https: bool = False,
        name: str | None = None,
        id: str | None = None,
        classes: str | None = None,
        disabled: bool = False,
    ):
        """
        Initialize the LabeledURL widget.

        Args:
            label: The label text to display in border title
            placeholder: Placeholder text for the URL field
            value: Initial URL value
            required: Whether this field is required (default: True)
            require_https: Whether to require HTTPS protocol (default: False)
            name: Name of the widget
            id: ID of the widget
            classes: CSS classes to apply
            disabled: Whether the widget is disabled
        """
        super().__init__(
            label=label,
            placeholder=placeholder,
            value=value,
            password=False,
            type="text",
            max_length=2048,  # Reasonable URL length limit
            name=name,
            id=id,
            classes=classes,
            disabled=disabled,
        )

        self.set_required(required)
        self.require_https = require_https

        # Set custom validator
        if require_https:
            self.set_custom_validator(self._validate_https_url)
        else:
            self.set_custom_validator(validate_url)

    def _validate_https_url(self, url: str) -> tuple[bool, str]:
        """Validate URL and require HTTPS."""
        is_valid, message = validate_url(url)

        if is_valid and not url.startswith("https://"):
            return False, "HTTPS required"

        return is_valid, message

    def get_protocol(self) -> str:
        """Extract the protocol from the URL (e.g., 'https')."""
        url_value = self.value.strip()
        if "://" in url_value:
            return url_value.split("://")[0]
        return ""

    def get_domain(self) -> str:
        """Extract the domain from the URL."""
        url_value = self.value.strip()
        if "://" in url_value:
            after_protocol = url_value.split("://", 1)[1]
            domain = after_protocol.split("/")[0]
            return domain
        return ""
