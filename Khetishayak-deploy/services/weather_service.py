from typing import List, Dict
from utils.api_helpers import get_weather_data, get_location_coordinates, estimate_soil_moisture

class WeatherService:
    """Weather monitoring and alert generation service."""

    def __init__(self):
        """Initialize weather service."""
        self.alert_rules = self._init_alert_rules()

    def _init_alert_rules(self) -> Dict:
        """Initialize alert generation rules."""
        return {
            'frost_alert': {
                'condition': lambda temp, *args: temp < 0,
                'severity': 'critical',
                'message': lambda temp, *args: f"FROST ALERT: Temperature dropping to {temp}°C. Protect crops immediately!",
                'recommendation': "Cover plants, run irrigation to raise soil temperature, or prepare frost protection measures"
            },
            'excessive_heat': {
                'condition': lambda temp, humidity, *args: temp > 38 and humidity < 30,
                'severity': 'high',
                'message': lambda temp, humidity, *args: f"Heat Stress Alert: {temp}°C with {humidity}% humidity. Risk of crop damage.",
                'recommendation': "Increase irrigation frequency, apply mulch, ensure proper ventilation"
            },
            'disease_risk': {
                'condition': lambda temp, humidity, *args: temp > 15 and temp < 28 and humidity > 80,
                'severity': 'high',
                'message': lambda temp, humidity, *args: f"Disease Risk: Conditions favorable for fungal diseases (T:{temp}°C, H:{humidity}%)",
                'recommendation': "Apply fungicide preventively, ensure good air circulation, avoid overhead watering"
            },
            'irrigation_needed': {
                'condition': lambda temp, humidity, rainfall, *args: rainfall < 5 and humidity < 40 and temp > 20,
                'severity': 'medium',
                'message': lambda temp, humidity, rainfall, *args: f"Irrigation Alert: Low moisture with high ET rate. No rain for extended period.",
                'recommendation': "Schedule irrigation, check soil moisture at 15-20cm depth, irrigate if moisture is below threshold"
            },
            'heavy_rain': {
                'condition': lambda temp, humidity, rainfall, *args: rainfall > 100,
                'severity': 'high',
                'message': lambda temp, humidity, rainfall, *args: f"Heavy Rain Alert: {rainfall}mm expected. Risk of waterlogging.",
                'recommendation': "Ensure proper drainage, avoid planting in waterlogged areas, harvest if ready"
            },
            'optimal_planting': {
                'condition': lambda temp, humidity, rainfall, *args: 18 <= temp <= 25 and 50 <= humidity <= 80 and 40 <= rainfall <= 80,
                'severity': 'low',
                'message': lambda temp, humidity, rainfall, *args: f"Optimal Planting Window: Ideal conditions detected (T:{temp}°C, H:{humidity}%)",
                'recommendation': "Excellent opportunity for planting. Soil temperature and moisture are ideal."
            }
        }

    def get_weather_alerts(self, latitude: float, longitude: float, crop_season: str = None) -> List[Dict]:
        """
        Generate weather-based alerts for a location.

        Args:
            latitude: Geographic latitude
            longitude: Geographic longitude
            crop_season: Current planting season (optional)

        Returns:
            List of alerts with type, severity, message, and recommendations
        """
        # Get current weather
        weather = get_weather_data(latitude, longitude)

        alerts = []

        temp = weather.get('temp', 20)
        humidity = weather.get('humidity', 60)
        rainfall = weather.get('clouds', 0)  # Using clouds as proxy for rainfall risk
        wind_speed = weather.get('wind_speed', 5)

        # Check each alert rule
        for alert_type, rule in self.alert_rules.items():
            try:
                if rule['condition'](temp, humidity, rainfall, wind_speed):
                    alert = {
                        'type': alert_type,
                        'severity': rule['severity'],
                        'message': rule['message'](temp, humidity, rainfall, wind_speed),
                        'recommendation': rule['recommendation'],
                        'weather': {
                            'temperature': temp,
                            'humidity': humidity,
                            'wind_speed': wind_speed
                        }
                    }
                    alerts.append(alert)
            except Exception as e:
                print(f"Error checking alert rule {alert_type}: {e}")

        return alerts

    def get_7day_forecast_alerts(self, latitude: float, longitude: float) -> Dict:
        """
        Generate alerts for 7-day forecast (mock implementation).

        Returns:
            Dictionary with day-by-day alerts
        """
        import random

        forecast = {}
        for day in range(1, 8):
            day_name = ['Tomorrow', 'Day 2', 'Day 3', 'Day 4', 'Day 5', 'Day 6', 'Day 7'][day - 1]

            # Mock forecast
            temp = random.uniform(15, 35)
            humidity = random.uniform(40, 90)
            rainfall_chance = random.uniform(0, 100)

            alerts = []
            if temp > 35:
                alerts.append("High temperature warning")
            if rainfall_chance > 70:
                alerts.append("Heavy rain expected")
            if humidity > 85:
                alerts.append("Disease risk due to high humidity")

            forecast[day_name] = {
                'temperature': round(temp, 1),
                'humidity': round(humidity, 1),
                'rainfall_chance': round(rainfall_chance, 1),
                'alerts': alerts
            }

        return forecast

    def calculate_irrigation_schedule(self, crop_name: str, rainfall: float, temperature: float, humidity: float) -> Dict:
        """
        Suggest irrigation schedule based on weather and crop.

        Returns:
            Dictionary with irrigation recommendations
        """
        soil_moisture = estimate_soil_moisture(rainfall, temperature, humidity)

        if crop_name.lower() in ['rice', 'sugarcane']:
            water_requirement = 'very high'
            critical_moisture = 60
            interval_days = 3
        elif crop_name.lower() in ['wheat', 'cotton']:
            water_requirement = 'high'
            critical_moisture = 50
            interval_days = 7
        else:
            water_requirement = 'medium'
            critical_moisture = 40
            interval_days = 10

        recommendation = "No irrigation needed" if soil_moisture > critical_moisture else "Irrigate soon"
        if soil_moisture < critical_moisture - 20:
            recommendation = "Urgent: Irrigate immediately"

        return {
            'crop': crop_name,
            'water_requirement': water_requirement,
            'soil_moisture': round(soil_moisture, 1),
            'critical_threshold': critical_moisture,
            'irrigation_interval_days': interval_days,
            'recommendation': recommendation,
            'next_irrigation': interval_days if soil_moisture > critical_moisture else 1
        }

# Example usage
if __name__ == "__main__":
    service = WeatherService()

    # Get alerts for Punjab
    alerts = service.get_weather_alerts(latitude=31.1471, longitude=75.3412, crop_season='Kharif')

    print("Weather Alerts for Punjab:")
    for alert in alerts:
        print(f"  [{alert['severity'].upper()}] {alert['message']}")
        print(f"      → {alert['recommendation']}\n")
