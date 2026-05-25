# Khetishayak - Complete Deployment & GitHub Upload Guide

**Project:** Khetishayak - Smart Agriculture AI Chatbot  
**Author:** omveer ahirwar  
**Version:** 1.0.0  
**License:** MIT  

---

## 📋 COMPLETE FILE STRUCTURE

### ✅ Files to Include in GitHub

```
Khetishayak/
│
├── app.py                          ✓ Main Flask application (350+ lines)
├── requirements.txt                ✓ Python dependencies
├── .gitignore                      ✓ Git ignore file
├── README.md                       ✓ Project documentation
├── LICENSE                         ✓ MIT License
├── Procfile                        ✓ Heroku deployment
├── runtime.txt                     ✓ Python version for Heroku
├── Dockerfile                      ✓ Docker containerization
├── docker-compose.yml              ✓ Docker Compose config
├── SETUP_INSTRUCTIONS.md           ✓ Step-by-step setup guide
├── IMPLEMENTATION_SUMMARY.md       ✓ Detailed feature docs
│
├── ml_models/
│   ├── __init__.py                 ✓
│   ├── crop_recommender.py         ✓ Crop recommendation ML
│   ├── disease_detector.py         ✓ Disease detection model
│   └── yield_predictor.py          ✓ Yield prediction model
│
├── services/
│   ├── __init__.py                 ✓
│   ├── crop_service.py             ✓ Crop recommendation service
│   ├── disease_service.py          ✓ Disease detection service
│   └── weather_service.py          ✓ Weather alerts service
│
├── utils/
│   ├── __init__.py                 ✓
│   ├── database.py                 ✓ SQLite database functions
│   ├── api_helpers.py              ✓ External API integration
│   └── image_processor.py          ✓ Image preprocessing
│
├── data/
│   ├── crop_database.json          ✓ Crop requirements (10 crops)
│   ├── disease_treatments.json     ✓ Disease treatments (7 diseases)
│   └── mock_weather_data.json      ✓ Sample weather data
│
├── templates/
│   └── index.html                  ✓ Web interface
│
└── static/
    ├── images/                     ✓ UI assets (favicon, etc)
    ├── audio/                      ✓ Empty folder for audio files
    └── uploads/                    ✓ Empty folder for temp files
```

### ❌ Files NOT to Include

```
.env                               ✗ Never! Contains API keys
venv/                             ✗ Virtual environment
__pycache__/                       ✗ Python cache
*.pyc                             ✗ Compiled Python files
*.egg-info/                       ✗ Egg info
agriculture.db                    ✗ Runtime database
uploads/                          ✗ Temporary files
.vscode/                          ✗ IDE settings
.idea/                            ✗ IDE settings
.DS_Store                         ✗ macOS files
Thumbs.db                         ✗ Windows files
```

---

## 🚀 QUICK START (3 MINUTES)

### 1. Clone & Setup
```bash
git clone https://github.com/yourusername/Khetishayak.git
cd Khetishayak
python -m venv venv
source venv/bin/activate          # Linux/Mac
venv\Scripts\activate             # Windows
pip install -r requirements.txt
```

### 2. Configure API Keys
```bash
# Create .env file
echo hugging_face=YOUR_TOKEN > .env
echo open_ai_key=YOUR_KEY >> .env
echo openweather_api_key=demo >> .env
```

Get API Keys:
- **OpenAI:** https://platform.openai.com/api-keys
- **HuggingFace:** https://huggingface.co/settings/tokens

### 3. Run Application
```bash
python app.py
```

### 4. Access
Open browser: **http://localhost:5000**

---

## 📝 STEP-BY-STEP SETUP INSTRUCTIONS

### STEP 1: Local Installation (10 minutes)

#### 1.1 Clone Repository
```bash
git clone https://github.com/yourusername/Khetishayak.git
cd Khetishayak
```

#### 1.2 Create Virtual Environment
**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Linux/Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
```

Verify: Command prompt should show `(venv)` prefix

#### 1.3 Install Dependencies
```bash
pip install -r requirements.txt
```

Wait 3-5 minutes for installation to complete.

#### 1.4 Create Environment File
Create `.env` file in project root:

```bash
# Windows
echo. > .env

# Linux/Mac
touch .env
```

Edit `.env` with text editor:
```
hugging_face=hf_YOUR_HUGGINGFACE_TOKEN
open_ai_key=sk-proj-YOUR_OPENAI_KEY
openweather_api_key=demo
```

#### 1.5 Create Required Directories
```bash
mkdir -p uploads
mkdir -p static/audio
```

---

### STEP 2: Run Application (1 minute)

```bash
python app.py
```

Wait for output:
```
============================================================
AGRICULTURE AI CHATBOT WITH ML FEATURES
============================================================
[ACTIVE] Chat Service
[ACTIVE] Disease Detection
[ACTIVE] Crop Recommendation
[ACTIVE] Weather Alerts
[ACTIVE] Yield Prediction
============================================================
Starting Flask server on http://localhost:5000
============================================================
```

### STEP 3: Test Application (5 minutes)

#### Test 1: Web Interface
- Open browser: http://localhost:5000
- Type a question
- Click "Send" or "Record"

#### Test 2: API Endpoints

**Health Check:**
```bash
curl http://localhost:5000/api/health
```

**Crop Recommendation:**
```bash
curl -X POST http://localhost:5000/api/recommend-crop \
  -H "Content-Type: application/json" \
  -d '{"location":"punjab","season":"Kharif","soil_ph":6.5}'
```

**Yield Prediction:**
```bash
curl -X POST http://localhost:5000/api/predict-yield \
  -H "Content-Type: application/json" \
  -d '{"crop":"Rice","rainfall":150,"temperature":25,"humidity":70,"soil_ph":6.5,"days_grown":100}'
```

**Weather Alerts:**
```bash
curl -X POST http://localhost:5000/api/weather-alerts \
  -H "Content-Type: application/json" \
  -d '{"location":"punjab"}'
```

All should return JSON responses!

---

### STEP 4: Push to GitHub (5 minutes)

#### 4.1 Create GitHub Account
Visit: https://github.com/signup

#### 4.2 Create New Repository
1. Go to: https://github.com/new
2. Name: `Khetishayak`
3. Visibility: **Public**
4. Click **Create repository**

#### 4.3 Push Code to GitHub

```bash
# Navigate to project
cd Khetishayak

# Initialize git
git init

# Add all files
git add .

# Create commit
git commit -m "Initial commit: Khetishayak v1.0.0"

# Add remote
git remote add origin https://github.com/yourusername/Khetishayak.git

# Push to GitHub
git push -u origin main
```

When prompted, enter:
- **Username:** Your GitHub username
- **Password:** Your GitHub personal access token (get from https://github.com/settings/tokens)

#### 4.4 Verify Upload
Visit: `https://github.com/yourusername/Khetishayak`

You should see all your files!

---

## 🌐 DEPLOYMENT OPTIONS

### OPTION 1: Heroku (Easiest - 10 minutes)

#### 1. Install Heroku CLI
```bash
# Windows
choco install heroku-cli

# Linux/Mac
curl https://cli.heroku.com/install.sh | sh
```

#### 2. Create Heroku Account
Visit: https://www.heroku.com

#### 3. Deploy
```bash
# Login
heroku login

# Create app
heroku create khetishayak-app-yourusername

# Set environment variables
heroku config:set hugging_face=YOUR_TOKEN -a khetishayak-app-yourusername
heroku config:set open_ai_key=YOUR_KEY -a khetishayak-app-yourusername
heroku config:set openweather_api_key=demo -a khetishayak-app-yourusername

# Deploy
git push heroku main

# View logs
heroku logs --tail -a khetishayak-app-yourusername
```

**Access at:** `https://khetishayak-app-yourusername.herokuapp.com`

### OPTION 2: AWS EC2 (Scalable - 30 minutes)

#### 1. Create EC2 Instance
- Go to AWS Console
- Create Ubuntu 22.04 LTS instance
- Create security group (allow ports: 22, 80, 443)
- Download key pair (.pem file)

#### 2. Connect to Server
```bash
chmod 400 your-key.pem
ssh -i your-key.pem ubuntu@YOUR_IP
```

#### 3. Install Dependencies
```bash
sudo apt update
sudo apt install -y python3-pip python3-venv git nginx supervisor
```

#### 4. Deploy Application
```bash
cd /home/ubuntu
git clone https://github.com/yourusername/Khetishayak.git
cd Khetishayak
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pip install gunicorn
```

#### 5. Configure .env
```bash
nano .env
# Add your API keys
```

#### 6. Setup Supervisor
```bash
sudo nano /etc/supervisor/conf.d/khetishayak.conf
```

Add:
```
[program:khetishayak]
directory=/home/ubuntu/Khetishayak
command=/home/ubuntu/Khetishayak/venv/bin/gunicorn app:app -b 0.0.0.0:8000
autostart=true
autorestart=true
user=ubuntu
```

#### 7. Setup Nginx
```bash
sudo nano /etc/nginx/sites-available/khetishayak
```

Add:
```
server {
    listen 80;
    server_name your-domain.com;
    
    location / {
        proxy_pass http://127.0.0.1:8000;
    }
}
```

#### 8. Enable and Start
```bash
sudo ln -s /etc/nginx/sites-available/khetishayak /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
sudo supervisorctl reread
sudo supervisorctl update
sudo supervisorctl start khetishayak
```

### OPTION 3: Docker (15 minutes)

#### 1. Install Docker
Visit: https://www.docker.com/products/docker-desktop

#### 2. Build & Run
```bash
# Build image
docker build -t khetishayak .

# Run container
docker run -d \
  -p 5000:5000 \
  -e hugging_face=YOUR_TOKEN \
  -e open_ai_key=YOUR_KEY \
  -e openweather_api_key=demo \
  --name khetishayak \
  khetishayak

# Check status
docker ps
curl http://localhost:5000/api/health
```

---

## 🐛 TROUBLESHOOTING

### Issue: "ModuleNotFoundError"
```bash
pip install -r requirements.txt
```

### Issue: "API key not found"
Check `.env` file format:
```
hugging_face=hf_xxxxx
open_ai_key=sk-proj-xxxxx
```

### Issue: "Port 5000 already in use"
**Windows:**
```bash
netstat -ano | findstr :5000
taskkill /PID <PID> /F
```

**Linux/Mac:**
```bash
lsof -i :5000
kill -9 <PID>
```

### Issue: "Database locked"
```bash
rm agriculture.db
python app.py
```

---

## ✅ SUCCESS CHECKLIST

- [ ] Python 3.10+ installed
- [ ] Repository cloned/downloaded
- [ ] Virtual environment created and activated
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] API keys configured in `.env`
- [ ] Flask server running (`python app.py`)
- [ ] Web interface accessible (http://localhost:5000)
- [ ] API endpoints responding (curl tests pass)
- [ ] Code pushed to GitHub
- [ ] Application deployed to Heroku/AWS/Docker

---

## 📊 WHAT'S INCLUDED

### Features
✅ Voice & text chat with GPT-3.5  
✅ Crop disease detection from photos  
✅ Crop recommendation engine  
✅ Real-time weather alerts  
✅ Yield prediction with ML  
✅ SQLite database  
✅ REST API endpoints  
✅ Web interface  

### ML Models
✅ Crop Recommender (weighted scoring)  
✅ Disease Detector (CNN-based)  
✅ Yield Predictor (linear regression)  

### Databases
✅ 10 major Indian crops  
✅ 7 disease profiles  
✅ Weather data integration  

### Deployment Options
✅ Local development  
✅ Heroku cloud  
✅ AWS EC2  
✅ Docker containers  

---

## 🔗 IMPORTANT LINKS

- **GitHub Repository:** https://github.com/yourusername/Khetishayak
- **OpenAI API Keys:** https://platform.openai.com/api-keys
- **HuggingFace Tokens:** https://huggingface.co/settings/tokens
- **Heroku Dashboard:** https://dashboard.heroku.com
- **AWS Console:** https://console.aws.amazon.com

---

## 📞 SUPPORT

- **Documentation:** See `README.md`, `SETUP_INSTRUCTIONS.md`, `IMPLEMENTATION_SUMMARY.md`
- **Issues:** Report on GitHub Issues tab
- **Contact:** omveer.ahirwar@example.com

---

## 📦 DEPENDENCIES

```
Flask==2.3.2                # Web framework
openai==0.27.8             # GPT-3.5 API
requests==2.31.0           # HTTP library
gTTS==2.3.2                # Text-to-speech
scikit-learn               # ML models
numpy                      # Numerical computing
pandas                     # Data processing
pillow                     # Image processing
opencv-python              # Computer vision
sqlalchemy                 # Database ORM
gunicorn                   # Production server
python-dotenv              # Environment variables
```

---

## 🎓 NEXT STEPS

1. **Customize UI** - Update `templates/index.html`
2. **Add more crops** - Expand `data/crop_database.json`
3. **Improve models** - Train with real data
4. **Mobile app** - React Native or Flutter
5. **SMS alerts** - Twilio integration
6. **Multi-language** - Hindi, Marathi, Telugu

---

**Made with ❤️ for Indian Farmers**

**Khetishayak** - *Empowering Agriculture with AI*

---

*Version 1.0.0 | May 16, 2026*  
*Author: omveer ahirwar*  
*License: MIT*
