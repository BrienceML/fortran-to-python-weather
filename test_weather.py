"""Unit tests for the Python translation of the Fortran weather program."""

import unittest

from weather import Weather


class TestWeather(unittest.TestCase):
    def setUp(self):
        self.weather = Weather(
            [78, 76, 80, 82, 85, 79, 75],
            [75, 70, 75, 76, 75, 70, 69],
            9,
            "P",
        )

    def test_average_high_temperature(self):
        result = self.weather.calculate_average_fahrenheit_high_temp()
        self.assertAlmostEqual(result, 79.28571428571429)

    def test_average_low_temperature(self):
        result = self.weather.calculate_average_fahrenheit_low_temp()
        self.assertAlmostEqual(result, 72.85714285714286)

    def test_weekly_high_temperature(self):
        self.assertEqual(self.weather.find_weekly_fahrenheit_high_temp(), 85)

    def test_weekly_low_temperature(self):
        self.assertEqual(self.weather.find_weekly_fahrenheit_low_temp(), 69)

    def test_partly_cloudy_description(self):
        self.weather.determine_description()
        self.assertEqual(self.weather.description, "PARTLY CLOUDY")


if __name__ == "__main__":
    unittest.main()
