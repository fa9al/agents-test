# Project memory: temp-converter

## Idea from the CEO
A small Python command-line tool that converts temperatures between Celsius and Fahrenheit, with unit tests.

## Goal
Build a small command-line tool that converts a numeric temperature between Celsius and Fahrenheit in both directions, printing the result. Include unit tests for the conversion logic.

## Tech stack
- Python 3.12 standard library only (argparse, unittest). No external packages, no internet.

## File structure
- `temp_converter.py` — pure conversion functions + `main()` CLI entry point (argparse).
- `tests/test_temp_converter.py` — unittest tests for the conversion functions.

## Decisions
- Conversion logic is kept in pure functions (`celsius_to_fahrenheit`, `fahrenheit_to_celsius`) separate from the CLI, so it is directly unit-testable.
- CLI: `python temp_converter.py <temperature> --to {c,f}` — converts the given value to the requested unit. `--to c` treats input as Fahrenheit→Celsius; `--to f` treats input as Celsius→F