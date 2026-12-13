"""Command-line tool that converts temperatures between Celsius and Fahrenheit.

Usage:
    python temp_converter.py <temperature> --to {c,f}

Examples:
    python temp_converter.py 100 --to f   # 100 C -> 212.00 F
    python temp_converter.py 212 --to c   # 212 F -> 100.00 C
"""

import argparse


def celsius_to_fahrenheit(celsius: float) -> float:
    """Convert a Celsius temperature to Fahrenheit."""
    return celsius * 9 / 5 + 32


def fahrenheit_to_celsius(fahrenheit: float) -> float:
    """Convert a Fahrenheit temperature to Celsius."""
    return (fahrenheit - 32) * 5 / 9


def main(argv=None) -> int:
    """Parse CLI arguments, convert the temperature and print the result.

    ``--to c`` treats the input as Fahrenheit and converts to Celsius.
    ``--to f`` treats the input as Celsius and converts to Fahrenheit.
    """
    parser = argparse.ArgumentParser(
        description=(
            "Convert a temperature between Celsius (C) and Fahrenheit (F). "
            "Use --to c to convert a Fahrenheit value to Celsius, "
            "and --to f to convert a Celsius value to Fahrenheit."
        )
    )
    parser.add_argument(
        "temperature",
        type=float,
        help="the temperature value to convert",
    )
    parser.add_argument(
        "--to",
        required=True,
        choices=["c", "f"],
        help='target unit: "c" converts to Celsius, "f" converts to Fahrenheit',
    )
    args = parser.parse_args(argv)

    if args.to == "c":
        result = fahrenheit_to_celsius(args.temperature)
        suffix = "C"
    else:
        result = celsius_to_fahrenheit(args.temperature)
        suffix = "F"

    print(f"{result:.2f} {suffix}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
