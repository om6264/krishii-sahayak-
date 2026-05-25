from ml_models.crop_recommender import CropRecommender
from utils.api_helpers import get_weather_data, get_location_coordinates
from typing import List, Dict, Optional

class CropService:
    """Crop recommendation service."""

    def __init__(self):
        """Initialize crop recommendation service."""
        self.recommender = CropRecommender()

    def recommend_crops_by_location(
        self,
        location_name: str,
        season: str,
        soil_ph: float,
        top_n: int = 5
    ) -> Dict:
        """
        Recommend crops based on location and conditions.

        Args:
            location_name: Name of location (state/district)
            season: Planting season (Kharif, Rabi, Zaid)
            soil_ph: Soil pH value
            top_n: Number of recommendations to return

        Returns:
            Dictionary with recommendations and location info
        """
        # Get location coordinates
        location_coords = get_location_coordinates(location_name)
        if not location_coords:
            return {
                'error': f"Location '{location_name}' not found",
                'available_locations': ['Punjab', 'Haryana', 'Maharashtra', 'Karnataka', 'Tamil Nadu']
            }

        # Get weather data
        weather = get_weather_data(
            location_coords['latitude'],
            location_coords['longitude']
        )

        # Get recommendations
        recommendations = self.recommender.recommend_crops(
            temperature=weather['temp'],
            rainfall=weather.get('clouds', 80),  # Mock rainfall from clouds
            soil_ph=soil_ph,
            season=season,
            top_n=top_n
        )

        return {
            'location': location_coords['location'],
            'season': season,
            'soil_ph': soil_ph,
            'weather': {
                'temperature': round(weather['temp'], 1),
                'humidity': round(weather['humidity'], 1),
                'description': weather['description']
            },
            'recommendations': recommendations,
            'total_recommendations': len(recommendations)
        }

    def recommend_crops_by_weather(
        self,
        temperature: float,
        rainfall: float,
        soil_ph: float,
        season: str,
        top_n: int = 5
    ) -> Dict:
        """
        Recommend crops based on direct weather input.

        Args:
            temperature: Average temperature in °C
            rainfall: Average rainfall in cm
            soil_ph: Soil pH value
            season: Planting season
            top_n: Number of recommendations

        Returns:
            Dictionary with recommendations
        """
        recommendations = self.recommender.recommend_crops(
            temperature=temperature,
            rainfall=rainfall,
            soil_ph=soil_ph,
            season=season,
            top_n=top_n
        )

        return {
            'season': season,
            'input_conditions': {
                'temperature': temperature,
                'rainfall': rainfall,
                'soil_ph': soil_ph
            },
            'recommendations': recommendations,
            'total_recommendations': len(recommendations)
        }

    def get_seasonal_crops(self, season: str) -> List[str]:
        """Get all crops suitable for a season."""
        return self.recommender.suggest_crop_for_season(season)

    def get_crop_details(self, crop_name: str) -> Optional[Dict]:
        """Get detailed information about a specific crop."""
        return self.recommender.get_crop_info(crop_name)

    def compare_crops(self, crop_names: List[str], temperature: float, rainfall: float, soil_ph: float) -> Dict:
        """
        Compare suitability of multiple crops for given conditions.

        Returns:
            Dictionary with comparison scores
        """
        comparison = {}

        for crop_name in crop_names:
            crop_info = self.get_crop_details(crop_name)
            if not crop_info:
                continue

            # Calculate score for this crop
            temp_score = self.recommender._calculate_temperature_score(
                temperature, crop_info['min_temp'], crop_info['max_temp']
            )
            rainfall_score = self.recommender._calculate_rainfall_score(
                rainfall, crop_info['rainfall_min'], crop_info['rainfall_max']
            )
            ph_score = self.recommender._calculate_soil_ph_score(
                soil_ph, crop_info['soil_ph_min'], crop_info['soil_ph_max']
            )

            overall = (temp_score * 0.35 + rainfall_score * 0.35 + ph_score * 0.3)

            comparison[crop_name] = {
                'overall_score': round(overall, 2),
                'temperature_match': round(temp_score, 2),
                'rainfall_match': round(rainfall_score, 2),
                'ph_match': round(ph_score, 2),
                'expected_yield': crop_info.get('expected_yield', 'N/A')
            }

        # Sort by overall score
        sorted_comparison = dict(sorted(comparison.items(), key=lambda x: x[1]['overall_score'], reverse=True))
        return sorted_comparison

# Example usage
if __name__ == "__main__":
    service = CropService()

    # Example 1: Get recommendations by location
    result = service.recommend_crops_by_location(
        location_name='Punjab',
        season='Kharif',
        soil_ph=6.5
    )
    print("Recommendations for Punjab, Kharif:")
    for crop in result['recommendations'][:3]:
        print(f"  {crop['crop']}: {crop['suitability_score']} score")

    # Example 2: Compare crops
    print("\nCrop Comparison:")
    comparison = service.compare_crops(
        ['Rice', 'Maize', 'Cotton'],
        temperature=28,
        rainfall=100,
        soil_ph=6.5
    )
    for crop, scores in comparison.items():
        print(f"  {crop}: {scores['overall_score']}")
