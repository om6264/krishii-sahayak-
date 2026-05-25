import requests
import os
from typing import Dict, Optional

def get_weather_data(latitude: float, longitude: float, api_key: Optional[str] = None) -> Dict:
    """
    Fetch weather data from OpenWeatherMap API.

    Args:
        latitude: Geographic latitude
        longitude: Geographic longitude
        api_key: OpenWeatherMap API key (from environment if not provided)

    Returns:
        Dictionary with weather data: {temp, humidity, rainfall_chance, description, wind_speed}
    """
    if not api_key:
        api_key = os.getenv('openweather_api_key', 'demo')

    # Using mock data for MVP if key is 'demo'
    if api_key == 'demo':
        return get_mock_weather(latitude, longitude)

    try:
        url = f"https://api.openweathermap.org/data/2.5/weather?lat={latitude}&lon={longitude}&appid={api_key}&units=metric"
        response = requests.get(url, timeout=5)
        response.raise_for_status()

        data = response.json()
        weather = {
            'temp': data['main']['temp'],
            'humidity': data['main']['humidity'],
            'description': data['weather'][0]['main'],
            'wind_speed': data['wind'].get('speed', 0),
            'clouds': data['clouds']['all'],
            'pressure': data['main']['pressure']
        }
        return weather
    except Exception as e:
        print(f"Error fetching weather: {e}")
        return get_mock_weather(latitude, longitude)

def get_mock_weather(latitude: float, longitude: float) -> Dict:
    """Return mock weather data for demo purposes."""
    import random

    return {
        'temp': random.uniform(15, 35),
        'humidity': random.uniform(40, 90),
        'description': random.choice(['Clear', 'Rainy', 'Cloudy', 'Partly Cloudy']),
        'wind_speed': random.uniform(0, 20),
        'clouds': random.uniform(0, 100),
        'pressure': 1013
    }

def get_location_coordinates(location_name: str) -> Optional[Dict]:
    """
    Convert location name to latitude and longitude.

    Args:
        location_name: City or state name

    Returns:
        Dictionary with {latitude, longitude, location_name} or None
    """
    # Mock location data for Indian states
    indian_locations = {
        'punjab': {'lat': 31.1471, 'lon': 75.3412},
        'haryana': {'lat': 29.0588, 'lon': 77.0745},
        'maharashtra': {'lat': 19.7515, 'lon': 75.7139},
        'karnataka': {'lat': 15.3173, 'lon': 75.7139},
        'tamil_nadu': {'lat': 11.1271, 'lon': 78.6569},
        'uttar_pradesh': {'lat': 27.1767, 'lon': 78.0081},
        'madhya_pradesh': {'lat': 22.9375, 'lon': 78.6553},
        'rajasthan': {'lat': 27.0238, 'lon': 74.2179},
        'west_bengal': {'lat': 24.8355, 'lon': 88.2381},
        'bihar': {'lat': 25.5941, 'lon': 85.1376}
    }

    location_key = location_name.lower().replace(' ', '_')
    if location_key in indian_locations:
        coords = indian_locations[location_key]
        return {
            'latitude': coords['lat'],
            'longitude': coords['lon'],
            'location': location_name.title()
        }
    return None

def calculate_rainfall_anomaly(current_rainfall: float, average_rainfall: float) -> float:
    """Calculate rainfall deviation from normal (in percentage)."""
    if average_rainfall == 0:
        return 0
    return ((current_rainfall - average_rainfall) / average_rainfall) * 100

def estimate_soil_moisture(rainfall: float, temperature: float, humidity: float) -> float:
    """
    Estimate soil moisture level (0-100 scale) based on weather.

    Returns:
        Soil moisture percentage
    """
    # Simple heuristic: rainfall adds moisture, temp reduces it
    moisture = 50 + (rainfall * 0.5) - (temperature * 0.3) + (humidity * 0.1)
    return max(0, min(100, moisture))
