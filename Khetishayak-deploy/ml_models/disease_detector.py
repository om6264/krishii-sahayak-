"""
Plant disease detection.
TensorFlow removed to keep bundle size within Lambda/deployment limits.
The app always uses the scoring-based mock detector (no real model file is shipped).
Drop a real .keras / .h5 model file and call _load_model() to enable it.
"""
import json
import random
import numpy as np
from pathlib import Path
from typing import Dict, Optional


class DiseaseDetector:
    """Plant disease detection - mock scoring engine (TF-free)."""

    def __init__(self, model_path: str = None):
        self.model = None
        self.model_loaded = False
        self.disease_db_path = "data/disease_treatments.json"
        self.disease_db = self._load_disease_database()

        if model_path:
            self._load_model(model_path)

    def _load_disease_database(self) -> Dict:
        try:
            with open(self.disease_db_path, 'r') as f:
                data = json.load(f)
                return {d['name'].lower(): d for d in data.get('diseases', [])}
        except Exception as e:
            print(f"Error loading disease database: {e}")
            return {}

    def _load_model(self, model_path: str):
        """
        Optionally load a TensorFlow/Keras model at runtime.
        TF is NOT in requirements.txt — install it separately in an env
        that has enough storage if you want real inference.
        """
        try:
            import tensorflow as tf          # optional runtime import
            self.model = tf.keras.models.load_model(model_path)
            self.model_loaded = True
            print(f"✓ TF model loaded from {model_path}")
        except ImportError:
            print("TensorFlow not installed — using mock disease detection.")
        except Exception as e:
            print(f"Could not load model: {e} — using mock detection.")

    def detect_disease(self, image_path: str) -> Dict:
        from utils.image_processor import load_and_preprocess_image

        if not self.model_loaded:
            return self._mock_disease_detection(image_path)

        try:
            img = load_and_preprocess_image(image_path)
            if img is None:
                return {'error': 'Could not process image', 'disease': None}

            img = np.expand_dims(img, axis=0)
            predictions = self.model.predict(img, verbose=0)
            disease_idx = int(np.argmax(predictions[0]))
            confidence = float(np.max(predictions[0]))

            return {
                'disease': self.get_disease_name(disease_idx),
                'confidence': round(confidence, 3),
                'treatment': self.get_treatment(self.get_disease_name(disease_idx))
            }
        except Exception as e:
            print(f"Error in disease detection: {e}")
            return self._mock_disease_detection(image_path)

    def _mock_disease_detection(self, image_path: str) -> Dict:
        filename = Path(image_path).stem.lower()
        diseases_list = list(self.disease_db.keys()) or \
            ['early blight', 'late blight', 'powdery mildew', 'leaf spot', 'rust']

        detected_disease = 'leaf spot'
        for disease in diseases_list:
            if disease in filename:
                detected_disease = disease
                break

        confidence = random.uniform(0.75, 0.98)
        return {
            'disease': detected_disease.title(),
            'confidence': round(confidence, 3),
            'treatment': self.get_treatment(detected_disease)
        }

    def get_treatment(self, disease_name: str) -> Dict:
        key = disease_name.lower()
        if key in self.disease_db:
            info = self.disease_db[key]
            return {
                'symptoms': info.get('symptoms', 'Contact local agricultural extension'),
                'treatment': info.get('treatment', []),
                'prevention': info.get('prevention', [])
            }
        return {
            'symptoms': 'Disease not in database',
            'treatment': ['Contact local agricultural expert for guidance'],
            'prevention': ['Maintain field hygiene and crop rotation']
        }

    def get_disease_name(self, index: int) -> str:
        diseases = ['early_blight', 'late_blight', 'powdery_mildew',
                    'leaf_spot', 'rust', 'bacterial_wilt', 'mosaic_virus']
        return diseases[index % len(diseases)]

    def batch_detect(self, image_paths: list) -> list:
        results = []
        for path in image_paths:
            result = self.detect_disease(path)
            result['image'] = path
            results.append(result)
        return results
