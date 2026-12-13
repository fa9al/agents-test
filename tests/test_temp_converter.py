"""Unit tests for temp_converter.py"""

import unittest

from temp_converter import celsius_to_fahrenheit, fahrenheit_to_celsius


class TestConversions(unittest.TestCase):
    """Test the pure conversion functions with well-known reference values."""

    def test_boiling_point_celsius_to_fahrenheit(self):
        self.assertEqual(celsius_to_fahrenheit(100), 212)

    def test_freezing_point_celsius_to_fahrenheit(self):
        self.assertEqual(celsius_to_fahrenheit(0), 32)

    def test_freezing_point_fahrenheit_to_celsius(self):
        self.assertEqual(fahrenheit_to_celsius(32), 0)

    def test_boiling_point_fahrenheit_to_celsius(self):
        self.assertEqual(fahrenheit_to_celsius(212), 100)

    def test_negative_temperature_fahrenheit_to_celsius(self):
        self.assertEqual(fahrenheit_to_celsius(-40), -40)

    def test_negative_temperature_celsius_to_fahrenheit(self):
        self.assertEqual(celsius_to_fahrenheit(-40), -40)

    def test_fractional_values(self):
        self.assertAlmostEqual(celsius_to_fahrenheit(37), 98.6)
        self.assertAlmostEqual(fahrenheit_to_celsius(98.6), 37.0)

    def test_round_trip_celsius(self):
        for value in (-50, 0, 10, 37, 100, 123.456):
            self.assertAlmostEqual(
                fahrenheit_to_celsius(celsius_to_fahrenheit(value)), value
            )

    def test_round_trip_fahrenheit(self):
        for value in (-40, 32, 70, 98.6, 212, 300.789):
            self.assertAlmostEqual(
                celsius_to_fahrenheit(fahrenheit_to_celsius(value)), value
            )

    def test_invalid_input_raises_type_error(self):
        """Passing a non-numeric string should raise a TypeError."""
        with self.assertRaises(TypeError):
            celsius_to_fahrenheit("invalid")
        with self.assertRaises(TypeError):
            fahrenheit_to_celsius("invalid")


if __name__ == "__main__":
    unittest.main()
