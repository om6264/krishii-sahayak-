import json
import numpy as np
from pathlib import Path
from typing import List, Dict, Optional

class CropRecommender:
    """ML-based crop recommendation engine using scoring algorithm."""

    def __init__(self, crop_database_path: str = "data/crop_database.json"):
        """Initialize recommender with crop database."""
        self.crop_db_path = crop_database_path
        self.crops = self._load_crop_database()

    def _load_crop_database(self) -> List[Dict]:
        """Load crop database from JSON file."""
        try:
            with open(self.crop_db_path, 'r') as f:
                data = json.load(f)
                return data.get('crops', [])
        except Exception as e:
            print(f"Error loading crop database: {e}")
            return []

    def _calculate_temperature_score(self, actual_temp: float, min_temp: float, max_temp: float) -> float:
        """Calculate suitability score based on temperature (0-1 scale)."""
        if min_temp <= actual_temp <= max_temp:
            # Crop is in optimal range - calculate proximity to midpoint
            optimal_temp = (min_temp + max_temp) / 2
            deviation = abs(actual_temp - optimal_temp)
            optimal_range = (max_temp - min_temp) / 2
            score = 1 - (deviation / optimal_range * 0.5)  # Max penalty of 0.5
            return max(0, score)
        else:
            # Crop is outside range - severe penalty
            if actual_temp < min_temp:
                penalty = (min_temp - actual_temp) / min_temp
            else:
                penalty = (actual_temp - max_temp) / actual_temp
            return max(0, 1 - penalty)

    def _calculate_rainfall_score(self, actual_rainfall: float, min_rainfall: float, max_rainfall: float) -> float:
        """Calculate suitability score based on rainfall (0-1 scale)."""
        if min_rainfall <= actual_rainfall <= max_rainfall:
            optimal_rainfall = (min_rainfall + max_rainfall) / 2
            deviation = abs(actual_rainfall - optimal_rainfall)
            optimal_range = (max_rainfall - min_rainfall) / 2
            score = 1 - (deviation / optimal_range * 0.5)
            return max(0, score)
        else:
            if actual_rainfall < min_rainfall:
                penalty = (min_rainfall - actual_rainfall) / min_rainfall
            else:
                penalty = (actual_rainfall - max_rainfall) / actual_rainfall
            return max(0, 1 - penalty)

    def _calculate_soil_ph_score(self, actual_ph: float, min_ph: float, max_ph: float) -> float:
        """Calculate suitability score based on soil pH (0-1 scale)."""
        if min_ph <= actual_ph <= max_ph:
            optimal_ph = (min_ph + max_ph) / 2
            deviation = abs(actual_ph - optimal_ph)
            optimal_range = (max_ph - min_ph) / 2
            score = 1 - (deviation / optimal_range * 0.5)
            return max(0, score)
        else:
            if actual_ph < min_ph:
                penalty = (min_ph - actual_ph) / min_ph
            else:
                penalty = (actual_ph - max_ph) / actual_ph
            return max(0, 1 - penalty)

    def _calculate_season_score(self, actual_season: str, crop_seasons: List[str]) -> float:
        """Calculate suitability score based on season (0 or 1)."""
        return 1.0 if actual_season in crop_seasons else 0.0

    def recommend_crops(
        self,
        temperature: float,
        rainfall: float,
        soil_ph: float,
        season: str,
        top_n: int = 5
    ) -> List[Dict]:
        """
        Recommend crops based on climate and soil conditions.

        Args:
            temperature: Average temperature in Celsius
            rainfall: Average annual rainfall in cm
            soil_ph: Soil pH (0-14 scale)
            season: Planting season (Kharif, Rabi, or Zaid)
            top_n: Number of top recommendations to return

        Returns:
            List of recommended crops with scores, sorted by suitability
        """
        recommendations = []

        for crop in self.crops:
            # Calculate individual component scores
            temp_score = self._calculate_temperature_score(
                temperature, crop['min_temp'], crop['max_temp']
            )
            rainfall_score = self._calculate_rainfall_score(
                rainfall, crop['rainfall_min'], crop['rainfall_max']
            )
            ph_score = self._calculate_soil_ph_score(
                soil_ph, crop['soil_ph_min'], crop['soil_ph_max']
            )
            season_score = self._calculate_season_score(season, crop['season'])

            # Weighted combination of scores
            # Weights: temperature=30%, rainfall=30%, soil_ph=20%, season=20%
            overall_score = (
                temp_score * 0.30 +
                rainfall_score * 0.30 +
                ph_score * 0.20 +
                season_score * 0.20
            )

            if overall_score > 0.3:  # Only include if score > 0.3 (30%)
                recommendations.append({
                    'crop': crop['name'],
                    'suitability_score': round(overall_score, 2),
                    'expected_yield': crop['expected_yield'],
                    'water_requirement': crop['water_requirement'],
                    'duration_days': crop['duration_days'],
                    'component_scores': {
                        'temperature': round(temp_score, 2),
                        'rainfall': round(rainfall_score, 2),
                        'soil_ph': round(ph_score, 2),
                        'season': round(season_score, 2)
                    }
                })

        # Sort by suitability score
        recommendations.sort(key=lambda x: x['suitability_score'], reverse=True)
        return recommendations[:top_n]

    def get_crop_info(self, crop_name: str) -> Optional[Dict]:
        """Get detailed information about a specific crop."""
        for crop in self.crops:
            if crop['name'].lower() == crop_name.lower():
                return crop
        return None

    def suggest_crop_for_season(self, season: str) -> List[str]:
        """Get list of crops suitable for a specific season."""
        return [crop['name'] for crop in self.crops if season in crop['season']]

# Example usage
if __name__ == "__main__":
    recommender = CropRecommender()

    # Example: Recommend crops for Punjab, Kharif season
    recommendations = recommender.recommend_crops(
        temperature=28,  # 28°C
        rainfall=100,    # 100 cm annual
        soil_ph=6.5,     # Neutral soil
        season='Kharif'
    )

    print("Recommended crops for Punjab, Kharif season:")
    for rec in recommendations:
        print(f"  {rec['crop']}: {rec['suitability_score']} - {rec['expected_yield']}")
