"""Main file for the Python translation of the Fortran weather program."""

from weather import Weather


def main():
    fahrenheit_highs = [78, 76, 80, 82, 85, 79, 75]
    fahrenheit_lows = [75, 70, 75, 76, 75, 70, 69]
    wind_speed = 9
    weather_code = "P"

    weather = Weather(
        fahrenheit_highs,
        fahrenheit_lows,
        wind_speed,
        weather_code,
    )

    weather.determine_description()
    weather.display_today_weather()
    weather.display_weekly_weather()


if __name__ == "__main__":
    main()
