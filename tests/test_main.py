"""Tests for the main module."""

from myproject.main import greet


def test_greet() -> None:
    """Test the greet function returns correct message."""
    result = greet("Alice")
    assert result == "Hello, Alice!"


def test_greet_with_empty_name() -> None:
    """Test the greet function with empty string."""
    result = greet("")
    assert result == "Hello, !"
