"""A small command-line greeting program."""

import argparse


def greet(name: str) -> str:
    """Return a friendly greeting for *name*."""
    cleaned_name = name.strip()
    if not cleaned_name:
        raise ValueError("name must not be empty")
    return f"Hello, {cleaned_name}!"


def main() -> None:
    parser = argparse.ArgumentParser(description="Greet someone by name.")
    parser.add_argument("name", help="Name of the person to greet")
    args = parser.parse_args()
    print(greet(args.name))


if __name__ == "__main__":
    main()
