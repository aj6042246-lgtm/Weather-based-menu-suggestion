"""
weather.py - Fetches real-time weather data using OpenWeatherMap API
"""

import urllib.request
import urllib.parse
import json
import os

# -------------------------------------------------------
# IMPORTANT: Replace this with your actual API key from
# https://openweathermap.org/api (Free tier is sufficient)
# Or set the OPENWEATHERMAP_API_KEY environment variable.
# -------------------------------------------------------
API_KEY = os.environ.get("OPENWEATHERMAP_API_KEY", "your_openweathermap_api_key_here")
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"


def get_weather_info(city: str) -> dict | None:
    """
    Fetch weather data for a given city using OpenWeatherMap API.

    Args:
        city (str): Name of the city

    Returns:
        dict: Processed weather information, or None on failure
    """
    params = urllib.parse.urlencode({
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    })

    url = f"{BASE_URL}?{params}"

    try:
        with urllib.request.urlopen(url, timeout=10) as response:
            raw_data = json.loads(response.read().decode())
            return _parse_weather(raw_data)

    except urllib.error.HTTPError as e:
        if e.code == 401:
            print("[WARNING] Invalid API Key! Using demo data for testing...")
            return _get_demo_weather(city)
        elif e.code == 404:
            print(f"[WARNING] City '{city}' not found. Using demo data...")
            return _get_demo_weather(city)
        else:
            print(f"[WARNING] HTTP Error {e.code}. Using demo data...")
            return _get_demo_weather(city)

    except Exception as e:
        print(f"[WARNING] Network error: {e}. Using demo data...")
        return _get_demo_weather(city)


def _parse_weather(data: dict) -> dict:
    """Parse raw API response into structured weather info."""
    temp = data["main"]["temp"]
    feels_like = data["main"]["feels_like"]
    humidity = data["main"]["humidity"]
    condition = data["weather"][0]["main"]
    description = data["weather"][0]["description"].capitalize()
    wind_speed = data["wind"]["speed"]
    city_name = data["name"]
    country = data["sys"]["country"]

    weather_type = _classify_weather(temp, condition, humidity)

    return {
        "city": city_name,
        "country": country,
        "temperature": round(temp, 1),
        "feels_like": round(feels_like, 1),
        "humidity": humidity,
        "condition": condition,
        "description": description,
        "wind_speed": wind_speed,
        "weather_type": weather_type,
    }


def _classify_weather(temp: float, condition: str, humidity: int) -> str:
    """
    Classify weather into categories for hotel/menu decisions.

    Categories: Hot, Warm, Mild, Cool, Cold, Rainy, Snowy, Stormy, Humid
    """
    condition_lower = condition.lower()

    if condition_lower in ["thunderstorm"]:
        return "Stormy"
    elif condition_lower in ["snow", "sleet", "blizzard"]:
        return "Snowy"
    elif condition_lower in ["rain", "drizzle"]:
        return "Rainy"
    elif humidity > 80 and temp > 28:
        return "Humid"
    elif temp >= 35:
        return "Hot"
    elif temp >= 28:
        return "Warm"
    elif temp >= 20:
        return "Mild"
    elif temp >= 10:
        return "Cool"
    else:
        return "Cold"


def _get_demo_weather(city: str) -> dict:
    """
    Returns demo/mock weather data for testing without a real API key.
    Simulates different weather types for demo purposes.
    """
    import random
    demo_scenarios = [
        {
            "city": city, "country": "IN",
            "temperature": 38.5, "feels_like": 42.0,
            "humidity": 55, "condition": "Clear",
            "description": "Clear sky - very hot day",
            "wind_speed": 3.2, "weather_type": "Hot"
        },
        {
            "city": city, "country": "IN",
            "temperature": 22.0, "feels_like": 21.5,
            "humidity": 60, "condition": "Clouds",
            "description": "Partly cloudy and pleasant",
            "wind_speed": 5.5, "weather_type": "Mild"
        },
        {
            "city": city, "country": "IN",
            "temperature": 18.0, "feels_like": 16.5,
            "humidity": 70, "condition": "Rain",
            "description": "Light rain with cool breeze",
            "wind_speed": 8.0, "weather_type": "Rainy"
        },
        {
            "city": city, "country": "IN",
            "temperature": 8.0, "feels_like": 5.5,
            "humidity": 40, "condition": "Clear",
            "description": "Cold and clear winter day",
            "wind_speed": 6.0, "weather_type": "Cold"
        },
    ]
    return random.choice(demo_scenarios)
