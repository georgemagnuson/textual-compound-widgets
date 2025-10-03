#!/usr/bin/env python3
"""
labeled_filename.py
===================
Generated: 2025-10-02
Purpose: LabeledLocalFileName widget with file path validation

This module provides a local filename/path input widget that extends LabeledInput with
built-in file path validation.

KEY FEATURES:
- File path validation
- Optional existence checking
- Path normalization
- Auto-sanitization on get_value()
- Visual validation feedback (red/green borders)
- Consistent embedded label design

USAGE:
    from components import LabeledLocalFileName

    # Simple file path field
    filepath = LabeledLocalFileName(
        label="File Path",
        placeholder="/path/to/file.txt",
        id="filepath"
    )

    # Required file path with existence check
    filepath = LabeledLocalFileName(
        label="Select File",
        placeholder="Enter file path",
        required=True,
        check_exists=True,
        id="file-input"
    )
"""

import os
from pathlib import Path
from .labeled_input import LabeledInput


class LabeledLocalFileName(LabeledInput):
    """
    A local filename/path input widget with integrated validation.

    This widget extends LabeledInput to provide file path validation,
    including optional existence checking and path normalization.
    """

    def __init__(
        self,
        label: str = "File Path",
        placeholder: str = "/path/to/file",
        value: str = "",
        required: bool = True,
        check_exists: bool = False,
        must_be_file: bool = False,  # If True, path must be a file (not directory)
        must_be_dir: bool = False,   # If True, path must be a directory (not file)
        name: str | None = None,
        id: str | None = None,
        classes: str | None = None,
        disabled: bool = False,
    ):
        """
        Initialize the LabeledLocalFileName widget.

        Args:
            label: The label text to display in border title
            placeholder: Placeholder text for the file path field
            value: Initial file path value
            required: Whether this field is required (default: True)
            check_exists: Whether to verify the path exists (default: False)
            must_be_file: Whether path must be a file (default: False)
            must_be_dir: Whether path must be a directory (default: False)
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
            max_length=512,  # Reasonable path length limit
            name=name,
            id=id,
            classes=classes,
            disabled=disabled,
        )

        self.set_required(required)
        self.check_exists = check_exists
        self.must_be_file = must_be_file
        self.must_be_dir = must_be_dir

        # Set custom validator
        self.set_custom_validator(self._validate_file_path)

    def _validate_file_path(self, path_str: str) -> tuple[bool, str]:
        """
        Validate file path.

        Args:
            path_str: File path as string

        Returns:
            Tuple of (is_valid, error_message)
        """
        if not path_str:
            if self._is_required:
                return False, "File path is required"
            return True, ""

        # Check for invalid characters (basic validation)
        invalid_chars = ['<', '>', '|', '\0']
        if any(char in path_str for char in invalid_chars):
            return False, "Path contains invalid characters"

        # Check existence if required
        if self.check_exists:
            path = Path(path_str).expanduser()

            if not path.exists():
                return False, "Path does not exist"

            if self.must_be_file and not path.is_file():
                return False, "Path must be a file"

            if self.must_be_dir and not path.is_dir():
                return False, "Path must be a directory"

        return True, "Valid path"

    def get_path(self) -> Path:
        """
        Get the path as a Path object with user expansion.

        Returns:
            Path object of the file path.
        """
        path_str = self.value.strip()
        return Path(path_str).expanduser()

    def get_normalized_path(self) -> str:
        """
        Get the normalized absolute path.

        Returns:
            Normalized absolute path as string.
        """
        try:
            path = self.get_path()
            return str(path.resolve())
        except Exception:
            return self.value.strip()

    def exists(self) -> bool:
        """
        Check if the file/directory exists.

        Returns:
            True if path exists, False otherwise.
        """
        try:
            return self.get_path().exists()
        except Exception:
            return False

    def is_file(self) -> bool:
        """
        Check if the path is a file.

        Returns:
            True if path is a file, False otherwise.
        """
        try:
            return self.get_path().is_file()
        except Exception:
            return False

    def is_dir(self) -> bool:
        """
        Check if the path is a directory.

        Returns:
            True if path is a directory, False otherwise.
        """
        try:
            return self.get_path().is_dir()
        except Exception:
            return False

    def get_filename(self) -> str:
        """
        Get just the filename (last component of path).

        Returns:
            Filename as string.
        """
        return self.get_path().name

    def get_parent_dir(self) -> str:
        """
        Get the parent directory of the path.

        Returns:
            Parent directory as string.
        """
        return str(self.get_path().parent)

    def get_extension(self) -> str:
        """
        Get the file extension.

        Returns:
            File extension including dot (e.g., ".txt"), or empty string.
        """
        return self.get_path().suffix
