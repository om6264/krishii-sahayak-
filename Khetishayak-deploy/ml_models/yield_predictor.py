import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression
from typing import Dict, Optional
import json

class YieldPredictor:
    """Predict crop yield using regression model."""

    def __init__(self):
        """Initialize yield predictor with trained model."""
        self.model = None
        self.scaler = StandardScaler()
        self.crop_yield_coefficients = self._load_default_coefficients()
        self._train_model()

    def _load_default_coefficients(self) -> Dict:
        """Load default crop-specific yield coefficients."""
        return {
            'rice': {'base': 45, 'rainfall_coeff': 0.1, 'temp_coeff': 0.5, 'ph_coeff': 2},
            'wheat': {'base': 40, 'rainfall_coeff': 0.08, 'temp_coeff': 0.6, 'ph_coeff': 1.5},
            'maize': {'base': 28, 'rainfall_coeff': 0.12, 'temp_coeff': 0.4, 'ph_coeff': 1.8},
            'cotton': {'base': 15, 'rainfall_coeff': 0.06, 'temp_coeff': 0.3, 'ph_coeff': 1.2},
            'sugarcane': {'base': 380, 'rainfall_coeff': 0.3, 'temp_coeff': 1.2, 'ph_coeff': 2.5},
            'groundnut': {'base': 12, 'rainfall_coeff': 0.05, 'temp_coeff': 0.25, 'ph_coeff': 1.0},
            'potato': {'base': 180, 'rainfall_coeff': 0.15, 'temp_coeff': 0.7, 'ph_coeff': 2.2},
            'tomato': {'base': 230, 'rainfall_coeff': 0.2, 'temp_coeff': 0.8, 'ph_coeff': 2.0},
        }

    def _train_model(self):
        """
        Train simple linear regression model on mock agricultural data.
        Features: rainfall, temperature, humidity, soil_ph, days_grown
        Target: yield (quintals/acre)
        """
        # Generate mock training data
        X_train = []
        y_train = []

        # Simulate 100 historical records
        np.random.seed(42)
        for _ in range(100):
            rainfall = np.random.uniform(30, 200)
            temperature = np.random.uniform(10, 35)
            humidity = np.random.uniform(40, 90)
            soil_ph = np.random.uniform(5.5, 8.0)
            days_grown = np.random.uniform(60, 180)

            # Simple yield formula: base + contributions from each factor
            yield_value = (
                35 +  # Base yield
                rainfall * 0.1 +
                temperature * 0.8 +
                humidity * 0.05 +
                soil_ph * 3 +
                days_grown * 0.05 +
                np.random.normal(0, 5)  # Random noise
            )

            X_train.append([rainfall, temperature, humidity, soil_ph, days_grown])
            y_train.append(max(5, yield_value))  # Minimum 5 quintals

        X_train = np.array(X_train)
        y_train = np.array(y_train)

        # Train model
        self.scaler.fit(X_train)
        X_train_scaled = self.scaler.transform(X_train)

        self.model = LinearRegression()
        self.model.fit(X_train_scaled, y_train)

    def predict_yield(
        self,
        crop_name: str,
        rainfall: float,
        temperature: float,
        humidity: float,
        soil_ph: float,
        days_grown: float
    ) -> Dict:
        """
        Predict crop yield using trained model.

        Args:
            crop_name: Name of crop
            rainfall: Total rainfall in cm
            temperature: Average temperature in Celsius
            humidity: Average humidity in percentage
            soil_ph: Soil pH (0-14)
            days_grown: Number of days grown so far

        Returns:
            Dictionary with {predicted_yield, confidence, factors}
        """
        try:
            # Prepare input features
            X = np.array([[rainfall, temperature, humidity, soil_ph, days_grown]])
            X_scaled = self.scaler.transform(X)

            # Predict
            predicted_yield = self.model.predict(X_scaled)[0]
            predicted_yield = max(5, min(500, predicted_yield))  # Clamp to reasonable range

            # Calculate confidence based on input validity
            confidence = self._calculate_confidence(
                rainfall, temperature, humidity, soil_ph, days_grown
            )

            # Identify most impactful factors
            factors = self._analyze_factors(rainfall, temperature, humidity, soil_ph, days_grown)

            return {
                'crop': crop_name.title(),
                'predicted_yield': round(predicted_yield, 2),
                'unit': 'quintals/acre',
                'confidence': round(confidence, 2),
                'factors': factors,
                'input': {
                    'rainfall': rainfall,
                    'temperature': temperature,
                    'humidity': humidity,
                    'soil_ph': soil_ph,
                    'days_grown': days_grown
                }
            }

        except Exception as e:
            print(f"Error predicting yield: {e}")
            return {
                'crop': crop_name.title(),
                'predicted_yield': None,
                'error': str(e)
            }

    def _calculate_confidence(
        self,
        rainfall: float,
        temperature: float,
        humidity: float,
        soil_ph: float,
        days_grown: float
    ) -> float:
        """Calculate prediction confidence based on input validity."""
        confidence = 1.0

        # Penalty for values outside typical ranges
        if rainfall < 20 or rainfall > 250:
            confidence *= 0.8
        if temperature < 5 or temperature > 40:
            confidence *= 0.8
        if soil_ph < 4 or soil_ph > 9:
            confidence *= 0.85
        if days_grown < 30 or days_grown > 200:
            confidence *= 0.8

        return max(0.5, confidence)

    def _analyze_factors(
        self,
        rainfall: float,
        temperature: float,
        humidity: float,
        soil_ph: float,
        days_grown: float
    ) -> Dict:
        """Analyze which factors most impact yield."""
        factors = {
            'rainfall': self._assess_factor(rainfall, 30, 200, "Rainfall"),
            'temperature': self._assess_factor(temperature, 15, 30, "Temperature"),
            'humidity': self._assess_factor(humidity, 50, 80, "Humidity"),
            'soil_ph': self._assess_factor(soil_ph, 6.0, 7.5, "Soil pH"),
            'days_grown': self._assess_factor(days_grown, 90, 150, "Days Grown")
        }

        # Sort by impact
        factors_sorted = sorted(factors.items(), key=lambda x: x[1]['impact'], reverse=True)
        return {k: v for k, v in factors_sorted}

    def _assess_factor(self, value: float, optimal_min: float, optimal_max: float, name: str) -> Dict:
        """Assess factor's contribution to yield."""
        optimal_mid = (optimal_min + optimal_max) / 2

        if optimal_min <= value <= optimal_max:
            deviation = abs(value - optimal_mid)
            impact = 1 - (deviation / abs(optimal_max - optimal_min))
            status = "Optimal"
        else:
            impact = max(0, 1 - abs(value - optimal_mid) / optimal_mid)
            status = "Suboptimal"

        return {
            'value': round(value, 2),
            'status': status,
            'impact': round(impact, 2)
        }

    def adjust_prediction_for_crop(self, crop_name: str, base_prediction: float) -> float:
        """Adjust yield prediction based on crop-specific coefficients."""
        crop_key = crop_name.lower()
        if crop_key in self.crop_yield_coefficients:
            coeff = self.crop_yield_coefficients[crop_key]
            # Apply crop-specific adjustment
            return base_prediction * (coeff['base'] / 35)  # Normalize to base crop
        return base_prediction

# Example usage
if __name__ == "__main__":
    predictor = YieldPredictor()

    # Example: Predict rice yield
    result = predictor.predict_yield(
        crop_name='Rice',
        rainfall=150,      # 150 cm
        temperature=25,    # 25°C
        humidity=70,       # 70%
        soil_ph=6.5,       # pH 6.5
        days_grown=100     # 100 days into season
    )

    print(f"Crop: {result['crop']}")
    print(f"Predicted Yield: {result['predicted_yield']} {result['unit']}")
    print(f"Confidence: {result['confidence']}")
    print(f"Top Factors: {list(result['factors'].keys())}")
