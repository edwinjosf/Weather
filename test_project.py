import pytest
from unittest.mock import patch
from project import get_weather_data, parse_weather_data, format_weather_info

# Mock weather data to simulate the API response
mock_weather_data = {
    'main': {
        'temp': 22.5,
        'humidity': 60
    },
    'weather': [{
        'description': 'clear sky'
    }],
    'wind': {
        'speed': 3.5
    }
}

# Test get_weather_data by mocking the API call
@patch('project.requests.get')
def test_get_weather_data(mock_get):
    # Mock the response object and status_code
    mock_get.return_value.status_code = 200
    mock_get.return_value.json.return_value = mock_weather_data
    
    # Test with a city input
    weather_data = get_weather_data('London', 'city', 'metric')
    assert weather_data is not None
    assert weather_data['main']['temp'] == 22.5
    assert weather_data['weather'][0]['description'] == 'clear sky'

# Test parse_weather_data
def test_parse_weather_data():
    parsed_data = parse_weather_data(mock_weather_data)
    assert parsed_data is not None
    assert parsed_data['temperature'] == 22.5
    assert parsed_data['humidity'] == 60
    assert parsed_data['description'] == 'clear sky'
    assert parsed_data['wind_speed'] == 3.5

# Test format_weather_info
def test_format_weather_info():
    parsed_data = parse_weather_data(mock_weather_data)
    formatted_info = format_weather_info(parsed_data)
    
    expected_output = (
        "Temperature: 22.5°C\n"
        "Weather: Clear sky\n"
        "Humidity: 60%\n"
        "Wind Speed: 3.5 m/s"
    )
    
    assert formatted_info == expected_output