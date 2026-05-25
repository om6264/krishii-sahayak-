import os
import openai
from ml_models.disease_detector import DiseaseDetector
from utils.database import add_disease_detection
from typing import Dict

class DiseaseService:
    """Disease detection and treatment recommendation service."""

    def __init__(self):
        """Initialize disease service."""
        self.detector = DiseaseDetector()
        openai.api_key = os.getenv('open_ai_key')

    def analyze_disease(self, image_path: str, crop_type: str = "plant") -> Dict:
        """
        Analyze plant disease from image and provide recommendations.

        Args:
            image_path: Path to plant image
            crop_type: Type of crop (tomato, potato, rice, etc.)

        Returns:
            Dictionary with disease info, treatment, and GPT-generated advice
        """
        # Detect disease
        detection = self.detector.detect_disease(image_path)

        if 'error' in detection:
            return detection

        disease_name = detection['disease']
        confidence = detection['confidence']
        treatment = detection['treatment']

        # Generate farmer-friendly advice using GPT-3.5
        advice = self._generate_treatment_advice(disease_name, crop_type, treatment)

        result = {
            'disease': disease_name,
            'confidence': confidence,
            'crop': crop_type,
            'image_path': image_path,
            'treatment': treatment,
            'farmer_advice': advice,
            'severity': self._assess_severity(confidence)
        }

        # Save to database
        try:
            add_disease_detection(
                image_name=image_path,
                disease_name=disease_name,
                confidence=confidence,
                treatment=treatment
            )
        except Exception as e:
            print(f"Note: Could not save detection to database: {e}")

        return result

    def _generate_treatment_advice(self, disease_name: str, crop_type: str, treatment_info: Dict) -> str:
        """Generate farmer-friendly treatment advice using GPT-3.5."""
        try:
            prompt = f"""I'm a farmer and I have {disease_name} on my {crop_type} crop.

Here's what I know about treating it:
- Symptoms: {treatment_info.get('symptoms', 'Unknown')}
- Treatment steps: {', '.join(treatment_info.get('treatment', []))}
- Prevention: {', '.join(treatment_info.get('prevention', []))}

Please provide:
1. A simple explanation of what this disease is
2. Immediate actions I should take (in simple language)
3. Timeline for recovery
4. Local resources or products I might use

Keep it practical and farmer-friendly."""

            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a helpful agricultural extension officer advising farmers."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=300,
                temperature=0.7
            )

            return response['choices'][0]['message']['content']
        except Exception as e:
            print(f"Error generating advice: {e}")
            return "Unable to generate detailed advice at this moment. Please consult local agricultural expert."

    def _assess_severity(self, confidence: float) -> str:
        """Assess disease severity based on confidence score."""
        if confidence > 0.9:
            return "Severe - Immediate action required"
        elif confidence > 0.75:
            return "Moderate - Action needed soon"
        elif confidence > 0.6:
            return "Mild - Monitor and treat preventively"
        else:
            return "Uncertain - Consult agricultural expert"

    def batch_analyze(self, image_paths: list, crop_type: str = "plant") -> list:
        """Analyze multiple plant images."""
        results = []
        for image_path in image_paths:
            result = self.analyze_disease(image_path, crop_type)
            results.append(result)
        return results

    def get_treatment_steps(self, disease_name: str) -> Dict:
        """Get step-by-step treatment for disease."""
        return self.detector.get_treatment(disease_name)

    def identify_similar_diseases(self, disease_name: str) -> list:
        """Get list of similar diseases to cross-check."""
        # This would require a disease similarity database
        # For MVP, returning mock similar diseases
        disease_groups = {
            'early blight': ['late blight', 'leaf spot', 'septoria leaf spot'],
            'late blight': ['early blight', 'downy mildew'],
            'powdery mildew': ['downy mildew', 'rust'],
            'leaf spot': ['early blight', 'septoria leaf spot'],
            'rust': ['powdery mildew', 'stem rust']
        }

        return disease_groups.get(disease_name.lower(), [])

# Example usage
if __name__ == "__main__":
    service = DiseaseService()

    # Example: Analyze plant disease
    result = service.analyze_disease(
        image_path="sample_tomato_leaf.jpg",
        crop_type="tomato"
    )

    print(f"Disease: {result['disease']}")
    print(f"Confidence: {result['confidence']}")
    print(f"Severity: {result['severity']}")
    print(f"\nFarmer Advice:\n{result['farmer_advice']}")
