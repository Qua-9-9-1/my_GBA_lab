"""Terminal styling and formatted logging utilities."""

from __future__ import annotations


def colorize(text: str, color: str) -> str:
    """Apply ANSI color escape codes to text."""
    colors = {
        "green": "\033[32m",
        "red": "\033[31m",
        "yellow": "\033[33m",
        "cyan": "\033[36m",
        "bold": "\033[1m",
        "reset": "\033[0m",
    }
    return f"{colors.get(color, '')}{text}{colors['reset']}"
