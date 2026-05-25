import os
import json
from flask import Flask, render_template, request, jsonify, url_for
from werkzeug.utils import secure_filename
from dotenv import load_dotenv
import openai
import requests
from gtts import gTTS
import string
import random

# Import ML services
from ml_models.crop_recommender import CropRecommender
from ml_models.disease_detector import DiseaseDetector
from ml_models.yield_predictor import YieldPredictor
from services.disease_service import DiseaseService
from services.crop_service import CropService
from services.weather_service import WeatherService
from utils.database import init_database, add_chat_record, add_disease_detection, add_crop_recommendation, add_weather_alert, add_yield_prediction
from utils.api_helpers import get_location_coordinates
from utils.image_processor import validate_image_file

# Load environment variables
load_dotenv()
hugging_face = os.getenv('hugging_face')
open_ai_key = os.getenv('open_ai_key')
openai.api_key = open_ai_key

# Initialize Flask app
app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
app.config['ALLOWED_EXTENSIONS'] = {'webm', 'jpg', 'jpeg', 'png', 'bmp'}

# Initialize database
init_database()

# Initialize ML services
disease_service = DiseaseService()
crop_service = CropService()
weather_service = WeatherService()
yield_predictor = YieldPredictor()

print("[OK] Flask app initialized with ML services")

# ==================== EXISTING CHAT FUNCTIONALITY ====================

def get_answer_openai(question):
    """Get agriculture advice from OpenAI GPT-3.5."""
    try:
        completion = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "I want you to act like a helpful agriculture chatbot and help farmers with their query"},
                {"role": "user", "content": "Give a Brief Of Agriculture Seasons in India"},
                {"role": "system", "content": "In India, the agricultural season consists of three major seasons: the Kharif (monsoon), the Rabi (winter), and the Zaid (summer) seasons. Each season has its own specific crops and farming practices.\n\n1. Kharif Season (Monsoon Season):\nThe Kharif season typically starts in June and lasts until September. This season is characterized by the onset of the monsoon rains, which are crucial for agricultural activities in several parts of the country. Major crops grown during this season include rice, maize, jowar (sorghum), bajra (pearl millet), cotton, groundnut, turmeric, and sugarcane. These crops thrive in the rainy conditions and are often referred to as rain-fed crops.\n\n2. Rabi Season (Winter Season):\nThe Rabi season usually spans from October to March. This season is characterized by cooler temperatures and lesser or no rainfall. Crops grown during the Rabi season are generally sown in October and harvested in March-April. The major Rabi crops include wheat, barley, mustard, peas, gram (chickpeas), linseed, and coriander. These crops rely mostly on irrigation and are well-suited for the drier winter conditions.\n\n3. Zaid Season (Summer Season):\nThe Zaid season occurs between March and June and is a transitional period between Rabi and Kharif seasons. This season is marked by warmer temperatures and relatively less rainfall. The Zaid crops are grown during this time and include vegetables like cucumber, watermelon, muskmelon, bottle gourd, bitter gourd, and leafy greens such as spinach and amaranth. These crops are generally irrigated and have a shorter growing period compared to Kharif and Rabi crops.\n\nThese three agricultural seasons play a significant role in India's agricultural economy and provide stability to food production throughout the year. Farmers adapt their farming practices and crop selection accordingly to make the best use of the prevailing climatic conditions in each season."},
                {"role": "user", "content": question}
            ]
        )
        return completion['choices'][0]['message']['content']
    except Exception as e:
        print(f"Error with OpenAI API: {e}")
        return "Sorry, I'm having trouble connecting. Please try again."

def text_to_audio(text, filename):
    """Convert text to audio using gTTS."""
    try:
        tts = gTTS(text, lang='en')
        tts.save(f'static/audio/{filename}.mp3')
    except Exception as e:
        print(f"Error generating audio: {e}")

def allowed_file(filename):
    """Check if file extension is allowed."""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']

def process_audio(filepath):
    """Transcribe audio to text using HuggingFace API."""
    try:
        API_URL = "https://api-inference.huggingface.co/models/jonatasgrosman/wav2vec2-large-xlsr-53-english"
        headers = {"Authorization": hugging_face}
        with open(filepath, "rb") as f:
            data = f.read()
        response = requests.post(API_URL, headers=headers, data=data)
        data = response.json()
        return data.get('text', 'Could not transcribe')
    except Exception as e:
        print(f"Error transcribing audio: {e}")
        return "Error transcribing audio"

def process_text(text):
    """Process text query and generate audio response."""
    try:
        return_text = get_answer_openai(text)
        res = ''.join(random.choices(string.ascii_uppercase + string.digits, k=8))
        text_to_audio(return_text, res)
        return {"text": return_text, "voice": f"{res}.mp3"}
    except Exception as e:
        print(f"Error processing text: {e}")
        return {"text": "Sorry, I encountered an error.", "voice": None}

# ==================== EXISTING ROUTES ====================

@app.route('/')
def index():
    """Serve main chat interface."""
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    """Handle chat requests (text or audio)."""
    try:
        if 'audio' in request.files:
            audio = request.files['audio']
            if audio and allowed_file(audio.filename):
                filename = secure_filename(audio.filename)
                filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
                audio.save(filepath)
                transcription = process_audio(filepath)
                return jsonify({'text': transcription})

        text = request.form.get('text')
        if text:
            response = process_text(text)
            add_chat_record(text, response.get('text', ''))
            return jsonify({'text': response['text'], 'voice': url_for('static', filename='audio/' + response['voice']) if response.get('voice') else None})

        return jsonify({'error': 'Invalid request'}), 400
    except Exception as e:
        print(f"Error in chat endpoint: {e}")
        return jsonify({'error': str(e)}), 500

# ==================== NEW ML FEATURES - DISEASE DETECTION ====================

@app.route('/api/detect-disease', methods=['POST'])
def detect_disease_api():
    """API endpoint for crop disease detection."""
    try:
        if 'image' not in request.files:
            return jsonify({'error': 'No image provided'}), 400

        image = request.files['image']
        if not allowed_file(image.filename):
            return jsonify({'error': 'File type not supported. Use: jpg, png, bmp'}), 400

        # Save image
        filename = secure_filename(image.filename)
        image_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        image.save(image_path)

        # Get crop type from form
        crop_type = request.form.get('crop_type', 'plant')

        # Analyze disease
        result = disease_service.analyze_disease(image_path, crop_type)

        return jsonify(result)
    except Exception as e:
        print(f"Error in disease detection: {e}")
        return jsonify({'error': str(e)}), 500

# ==================== NEW ML FEATURES - CROP RECOMMENDATION ====================

@app.route('/api/recommend-crop', methods=['POST'])
def recommend_crop_api():
    """API endpoint for crop recommendation."""
    try:
        data = request.get_json()

        location = data.get('location')
        season = data.get('season')
        soil_ph = float(data.get('soil_ph', 6.5))
        temperature = data.get('temperature')
        rainfall = data.get('rainfall')

        # If location provided, get weather data
        if location:
            result = crop_service.recommend_crops_by_location(location, season, soil_ph)
        # If weather data provided directly
        elif temperature and rainfall:
            temperature = float(temperature)
            rainfall = float(rainfall)
            result = crop_service.recommend_crops_by_weather(temperature, rainfall, soil_ph, season)
        else:
            return jsonify({'error': 'Provide either location or weather data'}), 400

        # Save to database
        try:
            add_crop_recommendation(
                location or f"T:{temperature} R:{rainfall}",
                season,
                [rec['crop'] for rec in result.get('recommendations', [])]
            )
        except:
            pass

        return jsonify(result)
    except Exception as e:
        print(f"Error in crop recommendation: {e}")
        return jsonify({'error': str(e)}), 500

# ==================== NEW ML FEATURES - WEATHER ALERTS ====================

@app.route('/api/weather-alerts', methods=['POST'])
def weather_alerts_api():
    """API endpoint for weather-based alerts."""
    try:
        data = request.get_json()

        location = data.get('location')
        latitude = data.get('latitude')
        longitude = data.get('longitude')
        crop_season = data.get('season')

        # Get coordinates if location provided
        if location and not (latitude and longitude):
            coords = get_location_coordinates(location)
            if coords:
                latitude = coords['latitude']
                longitude = coords['longitude']
            else:
                return jsonify({'error': f'Location "{location}" not found'}), 400

        if not latitude or not longitude:
            return jsonify({'error': 'Provide location or coordinates'}), 400

        # Get alerts
        alerts = weather_service.get_weather_alerts(latitude, longitude, crop_season)

        # Save critical alerts to database
        try:
            for alert in alerts:
                if alert['severity'] in ['critical', 'high']:
                    add_weather_alert(
                        location or f"{latitude},{longitude}",
                        alert['type'],
                        alert['message'],
                        alert['severity']
                    )
        except:
            pass

        return jsonify({
            'location': location,
            'alerts': alerts,
            'total_alerts': len(alerts)
        })
    except Exception as e:
        print(f"Error in weather alerts: {e}")
        return jsonify({'error': str(e)}), 500

# ==================== NEW ML FEATURES - YIELD PREDICTION ====================

@app.route('/api/predict-yield', methods=['POST'])
def predict_yield_api():
    """API endpoint for yield prediction."""
    try:
        data = request.get_json()

        crop_name = data.get('crop')
        rainfall = float(data.get('rainfall', 100))
        temperature = float(data.get('temperature', 25))
        humidity = float(data.get('humidity', 60))
        soil_ph = float(data.get('soil_ph', 6.5))
        days_grown = float(data.get('days_grown', 90))

        if not crop_name:
            return jsonify({'error': 'Crop name required'}), 400

        # Predict yield
        prediction = yield_predictor.predict_yield(
            crop_name, rainfall, temperature, humidity, soil_ph, days_grown
        )

        # Save to database
        try:
            add_yield_prediction(
                crop_name,
                prediction.get('predicted_yield', 0),
                prediction.get('confidence', 0),
                data
            )
        except:
            pass

        return jsonify(prediction)
    except Exception as e:
        print(f"Error in yield prediction: {e}")
        return jsonify({'error': str(e)}), 500

# ==================== HEALTH CHECK ====================

@app.route('/api/health', methods=['GET'])
def health():
    """Health check endpoint."""
    return jsonify({
        'status': 'running',
        'services': {
            'chat': 'active',
            'disease_detection': 'active',
            'crop_recommendation': 'active',
            'weather_alerts': 'active',
            'yield_prediction': 'active'
        }
    })

# ==================== ERROR HANDLERS ====================

@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Endpoint not found'}), 404

@app.errorhandler(500)
def server_error(error):
    return jsonify({'error': 'Server error'}), 500

# ==================== RUN ====================

if __name__ == '__main__':
    print("=" * 60)
    print("AGRICULTURE AI CHATBOT WITH ML FEATURES")
    print("=" * 60)
    print("[ACTIVE] Chat Service")
    print("[ACTIVE] Disease Detection")
    print("[ACTIVE] Crop Recommendation")
    print("[ACTIVE] Weather Alerts")
    print("[ACTIVE] Yield Prediction")
    print("=" * 60)
    print("Starting Flask server on http://localhost:5000")
    print("=" * 60)
    app.run(debug=True, host='127.0.0.1', port=5000)
