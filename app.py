"""A small command-line greeting program."""

import argparse


def greet(name: str, language: str = "en") -> str:
    """Return a friendly greeting for *name* in the requested language."""
    cleaned_name = name.strip()
    if not cleaned_name:
        raise ValueError("name must not be empty")
    if language == "zh":
        return f"你好，{cleaned_name}！"
    return f"Hello, {cleaned_name}!"


def main() -> None:
    parser = argparse.ArgumentParser(description="Greet someone by name.")
    parser.add_argument("name", help="Name of the person to greet")
    parser.add_argument(
        "--language",
        choices=("en", "zh"),
        default="en",
        help="Greeting language (default: en)",
    )
    args = parser.parse_args()
    print(greet(args.name, args.language))


if __name__ == "__main__":
    main()
