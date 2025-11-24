"""Main module for myproject."""


def greet(name: str) -> str:
    """Return a greeting message.

    Args:
        name: The name to greet.

    Returns:
        A greeting string.
    """
    return f"Hello, {name}!"


def main() -> None:
    """Entry point for the application."""
    message = greet("World")
    print(message)


if __name__ == "__main__":
    main()
