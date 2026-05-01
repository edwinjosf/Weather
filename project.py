import os
import requests
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("OPENWEATHER_API_KEY")
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"

def get_weather_data(location, search_type="city", units="metric"):
    """Fetch weather data from the OpenWeatherMap API."""
    params = {
        "q": location if search_type == "city" else None,
        "zip": location if search_type == "zip" else None,
        "appid": API_KEY,
        "units": units
    }

    response = requests.get(BASE_URL, params=params)
    if response.status_code == 200:
        return response.json()
    else:
        print(f"Error fetching weather data: {response.status_code} - {response.text}")
        return None

def parse_weather_data(weather_data):
    """Extract useful weather information from the API response."""
    if weather_data:
        temp = weather_data['main']['temp']
        desc = weather_data['weather'][0]['description']
        humidity = weather_data['main']['humidity']
        wind_speed = weather_data['wind']['speed']
        return {
            'temperature': temp,
            'description': desc,
            'humidity': humidity,
            'wind_speed': wind_speed
        }
    return None

def format_weather_info(weather_info):
    """Format weather information for display."""
    if weather_info:
        result = f"Temperature: {weather_info['temperature']}°C\n"
        result += f"Weather: {weather_info['description'].capitalize()}\n"
        result += f"Humidity: {weather_info['humidity']}%\n"
        result += f"Wind Speed: {weather_info['wind_speed']} m/s"
        return result
    return "No weather information available."

def main():
    # Take user input for location and settings
    location = input("Enter the city name or zip code: ")
    search_type = input("Enter 'city' or 'zip': ").lower()
    units = input("Enter 'metric' or 'imperial': ").lower()

    # Fetch the weather data
    weather_data = get_weather_data(location, search_type, units)

    # Parse and format the data
    if weather_data:
        weather_info = parse_weather_data(weather_data)
        formatted_weather = format_weather_info(weather_info)
        print("\n" + formatted_weather)
    else:
        print("Unable to fetch weather data. Please check the location and try again.")

if __name__ == "__main__":
    main()
