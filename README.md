# Khetishayak - Smart Agriculture AI Chatbot

> **Advanced AI-powered agricultural decision support system for Indian farmers**

![Python](https://img.shields.io/badge/Python-3.13-blue)
![Flask](https://img.shields.io/badge/Flask-2.3.2-green)
![ML](https://img.shields.io/badge/ML-scikit--learn-orange)
![License](https://img.shields.io/badge/License-MIT-yellow)

**Developed by:** omveer ahirwar

---

## Overview

Khetishayak is an intelligent agricultural chatbot that combines voice/text interaction with advanced ML models to solve real-world farmer problems:

- 🌾 **Crop Recommendation** - Get best crop suggestions based on location, weather, soil
- 🔍 **Disease Detection** - Upload plant photos for instant disease identification
- ⛈️ **Weather Alerts** - Real-time alerts with actionable farming recommendations
- 📊 **Yield Prediction** - Forecast crop yield for better planning
- 💬 **AI Chat** - Ask agriculture questions powered by GPT-3.5

---

## Features

### 1. Crop Disease Detection
- Upload plant/leaf photos (JPG, PNG, BMP)
- Instant disease identification with confidence scores
- Farmer-friendly treatment recommendations
- Prevention tips from agriculture database

**Supported Diseases:**
- Early Blight, Late Blight
- Powdery Mildew, Leaf Spot
- Rust, Bacterial Wilt, Mosaic Virus

### 2. Crop Recommendation Engine
- Input: Location (state) + Season + Soil pH
- Output: Top 5 recommended crops with suitability scores
- ML Algorithm: Weighted scoring based on weather + soil + season
- Includes expected yield and water requirements

**Supported Crops (10):**
Rice, Wheat, Maize, Cotton, Sugarcane, Groundnut, Potato, Tomato, Onion, Mustard

### 3. Weather-Based Alerts
- Real-time weather monitoring
- 6 alert types: Frost, Heat Stress, Disease Risk, Irrigation Need, Heavy Rain, Optimal Planting
- Location-based automatic geocoding
- Irrigation scheduling recommendations

### 4. Yield Prediction
- ML regression model predicting crop yield
- Inputs: Rainfall, temperature, humidity, soil pH, days grown
- Output: Expected yield + confidence score + factor analysis
- Shows which factors most impact yield

### 5. Voice & Text Chat
- Record audio questions (speech-to-text via HuggingFace)
- Get voice responses (text-to-speech via Google)
- Agriculture Q&A with GPT-3.5 Turbo
- Persistent chat history in SQLite database

---

## Technology Stack

### Backend
- **Framework:** Flask 2.3.2
- **Language:** Python 3.13
- **Database:** SQLite3
- **APIs:** OpenAI GPT-3.5, HuggingFace Wav2Vec2, OpenWeatherMap

### ML/Data
- **ML Libraries:** scikit-learn, numpy, pandas
- **Image Processing:** OpenCV, Pillow
- **Audio:** gTTS (Google Text-to-Speech)

### Frontend
- **HTML5/CSS3** with Bootstrap 3.3.7
- **JavaScript/jQuery** for interactivity
- **Responsive Design** for mobile compatibility

---

## Project Structure

```
Khetishayak/
├── app.py                          # Main Flask application
├── requirements.txt                # Python dependencies
├── .env                            # API keys (create this)
├── README.md                       # This file
├── IMPLEMENTATION_SUMMARY.md       # Detailed feature documentation
│
├── ml_models/
│   ├── __init__.py
│   ├── crop_recommender.py         # Crop recommendation ML
│   ├── disease_detector.py         # Disease detection model
│   └── yield_predictor.py          # Yield prediction model
│
├── services/
│   ├── __init__.py
│   ├── crop_service.py             # Crop service layer
│   ├── disease_service.py          # Disease service layer
│   └── weather_service.py          # Weather service layer
│
├── utils/
│   ├── __init__.py
│   ├── database.py                 # SQLite database functions
│   ├── api_helpers.py              # External API integration
│   └── image_processor.py          # Image preprocessing
│
├── data/
│   ├── crop_database.json          # Crop requirements database
│   ├── disease_treatments.json     # Disease treatment database
│   └── mock_weather_data.json      # Sample weather data
│
├── templates/
│   └── index.html                  # Web interface
│
├── static/
│   ├── audio/                      # Generated audio responses
│   ├── images/                     # UI assets
│   └── uploads/                    # Temporary file storage
│
└── .gitignore                      # Git ignore file
```

---

## Installation & Setup

### Prerequisites
- Python 3.10 or higher
- pip (Python package manager)
- Git
- API Keys (get these):
  - OpenAI API Key: https://platform.openai.com/api-keys
  - HuggingFace Token: https://huggingface.co/settings/tokens

### Step 1: Clone Repository
```bash
git clone https://github.com/yourusername/Khetishayak.git
cd Khetishayak
```

### Step 2: Create Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Configure Environment Variables
Create `.env` file in project root:
```
hugging_face=your_huggingface_token_here
open_ai_key=your_openai_api_key_here
openweather_api_key=demo
```

### Step 5: Run Application
```bash
python app.py
```

**Access the application:** http://localhost:5000

---

## Usage Guide

### Web Interface
1. Open http://localhost:5000 in browser
2. **Chat:** Type questions or click "Record" for voice input
3. Disease detection, crop recommendations coming soon (UI tabs)

### API Endpoints

#### 1. Crop Recommendation
```bash
curl -X POST http://localhost:5000/api/recommend-crop \
  -H "Content-Type: application/json" \
  -d '{
    "location": "punjab",
    "season": "Kharif",
    "soil_ph": 6.5
  }'
```

#### 2. Crop Comparison
```bash
curl -X POST http://localhost:5000/api/recommend-crop \
  -H "Content-Type: application/json" \
  -d '{
    "temperature": 28,
    "rainfall": 100,
    "soil_ph": 6.5,
    "season": "Kharif"
  }'
```

#### 3. Weather Alerts
```bash
curl -X POST http://localhost:5000/api/weather-alerts \
  -H "Content-Type: application/json" \
  -d '{
    "location": "punjab"
  }'
```

#### 4. Yield Prediction
```bash
curl -X POST http://localhost:5000/api/predict-yield \
  -H "Content-Type: application/json" \
  -d '{
    "crop": "Rice",
    "rainfall": 150,
    "temperature": 25,
    "humidity": 70,
    "soil_ph": 6.5,
    "days_grown": 100
  }'
```

#### 5. Disease Detection
```bash
curl -X POST http://localhost:5000/api/detect-disease \
  -F "image=@plant_photo.jpg" \
  -F "crop_type=tomato"
```

#### 6. Health Check
```bash
curl http://localhost:5000/api/health
```

---

## Supported Locations

**Indian States:** Punjab, Haryana, Maharashtra, Karnataka, Tamil Nadu, Uttar Pradesh, Madhya Pradesh, Rajasthan, West Bengal, Bihar

---

## Database

SQLite database (`agriculture.db`) stores:
- Chat history
- Disease detections
- Crop recommendations
- Weather alerts
- Yield predictions

---

## Deployment

### Option 1: Heroku Deployment

1. **Create Heroku Account:** https://www.heroku.com/

2. **Install Heroku CLI:**
   ```bash
   # Windows
   choco install heroku-cli
   
   # Linux/Mac
   curl https://cli.heroku.com/install.sh | sh
   ```

3. **Login to Heroku:**
   ```bash
   heroku login
   ```

4. **Create Procfile** (in project root):
   ```
   web: gunicorn app:app
   ```

5. **Create runtime.txt** (in project root):
   ```
   python-3.10.13
   ```

6. **Add gunicorn to requirements.txt:**
   ```bash
   pip install gunicorn
   pip freeze > requirements.txt
   ```

7. **Deploy:**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   heroku create your-app-name
   git push heroku main
   ```

### Option 2: AWS Deployment

1. **Create EC2 Instance** (Ubuntu 22.04)

2. **SSH into instance:**
   ```bash
   ssh -i your-key.pem ubuntu@your-instance-ip
   ```

3. **Install dependencies:**
   ```bash
   sudo apt update
   sudo apt install python3-pip python3-venv nginx supervisor
   ```

4. **Clone repository:**
   ```bash
   cd /home/ubuntu
   git clone https://github.com/yourusername/Khetishayak.git
   cd Khetishayak
   ```

5. **Setup Python environment:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   pip install gunicorn
   ```

6. **Create supervisor config** at `/etc/supervisor/conf.d/khetishayak.conf`:
   ```
   [program:khetishayak]
   directory=/home/ubuntu/Khetishayak
   command=/home/ubuntu/Khetishayak/venv/bin/gunicorn app:app
   autostart=true
   autorestart=true
   user=ubuntu
   ```

7. **Setup Nginx** at `/etc/nginx/sites-available/khetishayak`:
   ```
   server {
       listen 80;
       server_name your-domain.com;
       
       location / {
           proxy_pass http://127.0.0.1:8000;
       }
   }
   ```

8. **Enable and restart services:**
   ```bash
   sudo supervisorctl reread
   sudo supervisorctl update
   sudo supervisorctl start khetishayak
   sudo systemctl restart nginx
   ```

### Option 3: Docker Deployment

**Create Dockerfile:**
```dockerfile
FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

ENV FLASK_APP=app.py
EXPOSE 5000

CMD ["python", "app.py"]
```

**Create docker-compose.yml:**
```yaml
version: '3'
services:
  web:
    build: .
    ports:
      - "5000:5000"
    environment:
      - FLASK_ENV=production
      - hugging_face=${HF_TOKEN}
      - open_ai_key=${OPENAI_KEY}
```

**Build and run:**
```bash
docker-compose up --build
```

---

## GitHub Upload Instructions

### Step 1: Create GitHub Repository
1. Go to https://github.com/new
2. Repository name: `Khetishayak`
3. Description: "Smart Agriculture AI Chatbot for Indian Farmers"
4. Choose: Public (for open source)
5. Click "Create repository"

### Step 2: Initialize Local Git
```bash
cd /path/to/Khetishayak
git init
git add .
git commit -m "Initial commit: Khetishayak - Agriculture AI Chatbot"
```

### Step 3: Add Remote and Push
```bash
git remote add origin https://github.com/yourusername/Khetishayak.git
git branch -M main
git push -u origin main
```

### Step 4: Files to Upload

**MUST INCLUDE:**
```
Khetishayak/
├── app.py                    ✓ Main application
├── requirements.txt          ✓ Dependencies
├── .gitignore               ✓ Git ignore
├── README.md                ✓ Documentation
├── ml_models/               ✓ ML models
├── services/                ✓ Services layer
├── utils/                   ✓ Utilities
├── data/                    ✓ Databases
├── templates/               ✓ HTML templates
├── static/                  ✓ CSS/JS/Images
├── Dockerfile               ✓ Docker config
├── docker-compose.yml       ✓ Docker compose
├── Procfile                 ✓ Heroku config
├── runtime.txt              ✓ Python version
└── IMPLEMENTATION_SUMMARY.md ✓ Feature docs
```

**DO NOT INCLUDE:**
```
.env                        ✗ Never commit API keys!
venv/                       ✗ Virtual environment
__pycache__/               ✗ Python cache
*.pyc                      ✗ Compiled files
agriculture.db             ✗ Runtime database
uploads/                   ✗ Temporary files
.vscode/                   ✗ IDE settings
```

### Step 5: Create .gitignore
```
# Environment
.env
.env.local

# Virtual Environment
venv/
ENV/

# Python
__pycache__/
*.py[cod]
*.egg-info/
dist/
build/

# Database
*.db
*.sqlite

# Runtime
uploads/
static/audio/
logs/

# IDE
.vscode/
.idea/
*.swp

# OS
.DS_Store
Thumbs.db
```

---

## Complete File List for GitHub

### Root Files
- `app.py` - Main Flask application (350+ lines)
- `requirements.txt` - All Python dependencies
- `.gitignore` - Git ignore configuration
- `README.md` - Project documentation
- `IMPLEMENTATION_SUMMARY.md` - Detailed feature documentation
- `Dockerfile` - Docker containerization
- `docker-compose.yml` - Docker Compose config
- `Procfile` - Heroku deployment config
- `runtime.txt` - Python version for Heroku

### Folder: `/ml_models/`
- `__init__.py`
- `crop_recommender.py` - Crop recommendation ML model
- `disease_detector.py` - Disease detection model
- `yield_predictor.py` - Yield prediction model

### Folder: `/services/`
- `__init__.py`
- `crop_service.py` - Crop recommendation service
- `disease_service.py` - Disease detection service
- `weather_service.py` - Weather alerts service

### Folder: `/utils/`
- `__init__.py`
- `database.py` - SQLite database functions
- `api_helpers.py` - External API integration
- `image_processor.py` - Image preprocessing

### Folder: `/data/`
- `crop_database.json` - Crop requirements database (10 crops)
- `disease_treatments.json` - Disease treatment database (7 diseases)
- `mock_weather_data.json` - Sample weather data

### Folder: `/templates/`
- `index.html` - Web interface (updated with Khetishayak branding)

### Folder: `/static/`
- `audio/` - Generated audio responses (empty on upload)
- `images/` - UI assets (favicon, etc.)

---

## Quick Start Commands

### Local Development
```bash
# Clone
git clone https://github.com/yourusername/Khetishayak.git
cd Khetishayak

# Setup
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt

# Configure
# Create .env file with your API keys

# Run
python app.py

# Access
# Open http://localhost:5000
```

### Test API Endpoints
```bash
# Crop recommendation
curl -X POST http://localhost:5000/api/recommend-crop \
  -H "Content-Type: application/json" \
  -d '{"location":"punjab","season":"Kharif","soil_ph":6.5}'

# Yield prediction
curl -X POST http://localhost:5000/api/predict-yield \
  -H "Content-Type: application/json" \
  -d '{"crop":"Rice","rainfall":150,"temperature":25,"humidity":70,"soil_ph":6.5,"days_grown":100}'

# Health check
curl http://localhost:5000/api/health
```

---

## Troubleshooting

### Issue: ModuleNotFoundError
**Solution:**
```bash
pip install -r requirements.txt
```

### Issue: API Key errors
**Solution:** Check `.env` file has correct keys from:
- OpenAI: https://platform.openai.com/api-keys
- HuggingFace: https://huggingface.co/settings/tokens

### Issue: Port 5000 already in use
**Solution:**
```bash
# Windows
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# Linux/Mac
lsof -i :5000
kill -9 <PID>
```

### Issue: Database locked
**Solution:**
```bash
rm agriculture.db
python app.py
```

---

## Performance Metrics

- **Crop Recommendation:** < 100ms
- **Yield Prediction:** < 50ms
- **Weather Alerts:** < 500ms
- **Database:** SQLite (lightweight)

---

## Future Enhancements

- [ ] Multi-language support (Hindi, Marathi, Telugu)
- [ ] Mobile app (React Native/Flutter)
- [ ] Real-time market price integration
- [ ] Farmer community forum
- [ ] SMS/WhatsApp notifications
- [ ] Integration with government schemes
- [ ] Advanced weather forecasting
- [ ] Soil health test kit scanner

---

## Contributing

Contributions welcome! Please:
1. Fork the repository
2. Create feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open Pull Request

---

## License

MIT License - see LICENSE file for details

---

## Support

For issues, questions, or suggestions:
- Open GitHub Issues: https://github.com/yourusername/Khetishayak/issues
- Email: omveer.ahirwar@example.com

---

## Acknowledgments

- OpenAI GPT-3.5 for conversational AI
- HuggingFace for speech recognition models
- Google Text-to-Speech (gTTS)
- scikit-learn for ML models
- Indian Ministry of Agriculture for crop data

---

**Developed with ❤️ for Indian Farmers**

**Khetishayak** - *Empowering Agriculture with AI*

---

*Last Updated: May 16, 2026*
*Version: 1.0.0*
*Author: omveer ahirwar*
