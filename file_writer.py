"""Utilities for writing generated project files to disk."""

from __future__ import annotations

from pathlib import Path


def create_folder(path: str) -> Path:
    """Create a folder and all missing parents."""
    folder = Path(path)
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def write_file(path: str, content: str) -> Path:
    """Create parent folders as needed and write file content."""
    file_path = Path(path)
    file_path.parent.mkdir(parents=True, exist_ok=True)
    file_path.write_text(content, encoding="utf-8")
    return file_path
