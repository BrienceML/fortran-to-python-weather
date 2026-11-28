"""Weather module converted from the original Fortran weather.f90 program."""


class Weather:
    """Stores and processes weekly weather information."""

    def __init__(self, fahrenheit_highs, fahrenheit_lows, wind_speed, weather_code):
        self.f_high_array = fahrenheit_highs
        self.f_low_array = fahrenheit_lows
        self.number_temperatures = len(fahrenheit_highs)
        self.wind_speed_mph = wind_speed
        self.weather_code = weather_code
        self.description = ""

    def calculate_average_fahrenheit_high_temp(self):
        return sum(self.f_high_array) / self.number_temperatures

    def calculate_average_fahrenheit_low_temp(self):
        return sum(self.f_low_array) / self.number_temperatures

    def find_weekly_fahrenheit_high_temp(self):
        highest_temp = self.f_high_array[0]
        for temperature in self.f_high_array[1:]:
            if temperature > highest_temp:
                highest_temp = temperature
        return highest_temp

    def find_weekly_fahrenheit_low_temp(self):
        lowest_temp = self.f_low_array[0]
        for temperature in self.f_low_array[1:]:
            if temperature < lowest_temp:
                lowest_temp = temperature
        return lowest_temp

    def determine_description(self):
        descriptions = {
            "S": "SUNNY",
            "P": "PARTLY CLOUDY",
            "C": "CLOUDY",
            "N": "CLEAR",
        }
        self.description = descriptions.get(self.weather_code, "UNKNOWN")

    def display_today_weather(self):
        print("SUNDAY FORECAST")
        print(f"High: {self.f_high_array[0]} (F) Low: {self.f_low_array[0]} (F)")
        print()

    def display_weekly_weather(self):
        days = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]
        print("THE WEEKLY FORECAST")
        print(f"Average Hi:  {self.calculate_average_fahrenheit_high_temp():.2f}")
        print(f"Average Low: {self.calculate_average_fahrenheit_low_temp():.2f}")
        print()
        print(f"Highest Weekly Temperature: {self.find_weekly_fahrenheit_high_temp()} (F)")
        print(f"Lowest Weekly Temperature:  {self.find_weekly_fahrenheit_low_temp()} (F)")
        print()
        for i in range(self.number_temperatures):
            print(days[i])
            print(f"High: {self.f_high_array[i]} (F) Low: {self.f_low_array[i]} (F)")
            print()
