# Weather App

#### Description:
This project is a terminal-based Python application that fetches and displays current weather information for a specified location using the OpenWeatherMap API. It allows the user to search by either city name or ZIP code and provides relevant weather data, such as temperature, weather conditions, humidity, and wind speed, with options for metric or imperial units. The project demonstrates essential skills in making HTTP requests, parsing JSON data, handling user input, and formatting output.

The motivation behind this project was to create a simple yet functional command-line tool that leverages an external API to provide useful information in a user-friendly manner. Additionally, testing is incorporated using `pytest` to ensure that core functions work as expected, focusing on writing modular code that can be easily maintained and extended.

## Design Overview

The weather app consists of three core components:

1. **Data Retrieval**: The app sends an HTTP request to the OpenWeatherMap API, retrieves JSON data, and ensures proper error handling if the request fails or if the user inputs invalid data.

2. **Data Parsing and Formatting**: Once the weather data is fetched, it is parsed to extract the necessary information, such as temperature, weather description, humidity, and wind speed. This data is then formatted into a clean, human-readable format for the user.

3. **User Interaction**: The app takes inputs from the user—such as location (city or ZIP code) and unit preferences (Celsius or Fahrenheit)—and displays the relevant weather information in the terminal.

### Key Features

- Fetches and displays current weather data based on user input (city name or ZIP code).
- Offers support for both metric and imperial units for temperature and wind speed.
- Simple and intuitive terminal-based user interface.
- Includes unit tests for core functionality using `pytest`.

## Project Structure

The project is organized into the following files:

### 1. `project.py`

This is the main file of the project, containing the primary functionality of the weather app. It includes the following functions:

- **`get_weather_data(location, search_type, units)`**: This function handles fetching weather data from the OpenWeatherMap API. It takes the location (city or ZIP code), search type (`city` or `zip`), and unit preferences (`metric` or `imperial`) as inputs. The function returns the weather data in JSON format.

- **`parse_weather_data(weather_data)`**: This function processes the raw JSON weather data to extract relevant information, such as temperature, weather description, humidity, and wind speed.

- **`format_weather_info(parsed_data)`**: This function formats the extracted weather information into a human-readable string to display to the user.

- **`main()`**: This function orchestrates the program's flow, collecting input from the user, calling the necessary functions, and displaying the results in the terminal.

### 2. `test_project.py`

This file contains unit tests for the functions defined in `project.py`. The tests ensure that each function works correctly and as expected, using `pytest` for testing. The tests are structured as follows:

- **`test_get_weather_data()`**: This test mocks the API request and simulates fetching weather data. It verifies that the function handles the response correctly and returns the expected structure.

- **`test_parse_weather_data()`**: This test checks that the `parse_weather_data()` function correctly extracts temperature, description, humidity, and wind speed from the mock API response.

- **`test_format_weather_info()`**: This test ensures that the `format_weather_info()` function formats the weather information correctly, producing a clean output that matches the expected format.

### 3. `requirements.txt`

This file lists the dependencies required to run the weather app, namely `requests`, `pytest`, and `python-dotenv`. It ensures that anyone who clones the project can install the necessary libraries quickly.

### 4. `.env.example`

A template showing the environment variable required to run the app. Copy this file to `.env` and fill in your own API key — the `.env` file itself is excluded from version control.

## Design Choices

The project was designed with simplicity and modularity in mind. Each function in `project.py` handles a distinct task, making the code more maintainable and easier to test. Initially, the app was designed with a graphical user interface (GUI) using `tkinter`, but I decided to remove it in favor of a terminal-based interface to keep the project lightweight and focused on core functionality.

For testing, I chose to mock the API calls using `unittest.mock` to avoid making actual HTTP requests during testing. This speeds up the tests and ensures that they are not dependent on network connectivity or API availability. The functions are designed to be testable individually, ensuring that errors can be isolated and fixed efficiently.

API keys are managed via environment variables using `python-dotenv`, keeping credentials out of source control.

## How to Use the App

1. Install the necessary dependencies by running:
   ```bash
   pip install -r requirements.txt
   ```

2. Create a `.env` file in the project root based on the provided template:
   ```bash
   cp .env.example .env
   ```
   Then open `.env` and replace the placeholder with your actual [OpenWeatherMap API key](https://openweathermap.org/api).

3. Run the program in the terminal by executing:
    ```bash
    python project.py
    ```

4. Follow the prompts to enter the location (city name or ZIP code), search type, and unit preference. The app will then display the current weather information.

    ### Example
    ```bash
    Enter the city name or zip code: London
    Enter 'city' or 'zip': city
    Enter 'metric' or 'imperial': metric

    Temperature: 15.5°C
    Weather: Clear sky
    Humidity: 55%
    Wind Speed: 3.2 m/s
    ```

## Conclusion

This project demonstrates how to interact with an external API, parse JSON data, and build a simple command-line tool for retrieving and displaying weather information. The modular approach, along with the inclusion of unit tests, ensures that the app is maintainable, testable, and easy to extend with additional features in the future.
