# Khetishayak - Step-by-Step Setup & Deployment Guide

**Author:** omveer ahirwar  
**Project:** Khetishayak - Smart Agriculture AI Chatbot  
**Version:** 1.0.0

---

## Table of Contents
1. [Local Installation](#1-local-installation)
2. [Running the Application](#2-running-the-application)
3. [Testing Endpoints](#3-testing-endpoints)
4. [GitHub Upload](#4-github-upload)
5. [Deployment Options](#5-deployment-options)

---

## 1. Local Installation

### Step 1.1: System Requirements
- **OS:** Windows 10+, macOS 10.15+, Ubuntu 20.04+
- **Python:** 3.10 or higher
- **RAM:** 4GB minimum
- **Disk Space:** 2GB

### Step 1.2: Install Python
Download from: https://www.python.org/downloads/

**Verify Installation:**
```bash
python --version
pip --version
```

### Step 1.3: Clone Repository
```bash
git clone https://github.com/yourusername/Khetishayak.git
cd Khetishayak
```

Or if downloading as ZIP:
```bash
# Extract ZIP file
cd Khetishayak
```

### Step 1.4: Create Virtual Environment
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

**Verify activation:** You should see `(venv)` in terminal prompt.

### Step 1.5: Install Dependencies
```bash
pip install -r requirements.txt
```

This installs:
- Flask (web framework)
- OpenAI (GPT-3.5 API)
- HuggingFace (speech recognition)
- scikit-learn (ML models)
- numpy, pandas (data processing)
- OpenCV, Pillow (image processing)
- gTTS (text-to-speech)
- sqlalchemy (database)

**Installation time:** 3-5 minutes

---

## 2. Running the Application

### Step 2.1: Get API Keys

#### OpenAI API Key (Required)
1. Go to https://platform.openai.com/api-keys
2. Sign up or login
3. Click "Create new secret key"
4. Copy the key (starts with `sk-...`)
5. **KEEP IT SECRET - Don't share!**

#### HuggingFace Token (Required)
1. Go to https://huggingface.co/settings/tokens
2. Sign up or login
3. Click "New token"
4. Set permissions to "Read"
5. Copy the token (starts with `hf_...`)

#### OpenWeather API Key (Optional)
1. Go to https://openweathermap.org/api
2. Get a free API key
3. Or use `demo` to test without real API

### Step 2.2: Create Environment File
Create `.env` file in project root:

```bash
# Windows: Create file manually or use:
echo. > .env

# Linux/Mac:
touch .env
```

**Edit `.env` with your API keys:**
```
hugging_face=hf_YOUR_HUGGINGFACE_TOKEN_HERE
open_ai_key=sk-proj-YOUR_OPENAI_KEY_HERE
openweather_api_key=demo
```

### Step 2.3: Create Directories (if needed)
```bash
mkdir -p uploads
mkdir -p static/audio
```

### Step 2.4: Start Flask Server
```bash
python app.py
```

**Expected Output:**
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

### Step 2.5: Access Application
Open browser and go to: **http://localhost:5000**

You should see: "Khetishayak - Smart Agriculture Assistant"

### Step 2.6: Stop Server
Press `Ctrl+C` in terminal to stop server.

---

## 3. Testing Endpoints

### Test 1: Health Check (Verify all services running)
```bash
curl http://localhost:5000/api/health
```

**Expected Response:**
```json
{
  "status": "running",
  "services": {
    "chat": "active",
    "disease_detection": "active",
    "crop_recommendation": "active",
    "weather_alerts": "active",
    "yield_prediction": "active"
  }
}
```

### Test 2: Crop Recommendation
```bash
curl -X POST http://localhost:5000/api/recommend-crop \
  -H "Content-Type: application/json" \
  -d '{
    "location": "punjab",
    "season": "Kharif",
    "soil_ph": 6.5
  }'
```

**Expected Response:**
```json
{
  "location": "Punjab",
  "season": "Kharif",
  "soil_ph": 6.5,
  "recommendations": [
    {
      "crop": "Sugarcane",
      "suitability_score": 0.88,
      "expected_yield": "400 quintals/acre"
    },
    ...
  ]
}
```

### Test 3: Yield Prediction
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

**Expected Response:**
```json
{
  "crop": "Rice",
  "predicted_yield": 97.19,
  "unit": "quintals/acre",
  "confidence": 1.0
}
```

### Test 4: Weather Alerts
```bash
curl -X POST http://localhost:5000/api/weather-alerts \
  -H "Content-Type: application/json" \
  -d '{
    "location": "punjab"
  }'
```

### Test 5: Chat Endpoint
```bash
curl -X POST http://localhost:5000/chat \
  -d "text=What is the best time to plant rice?" \
  --form "text=What is the best time to plant rice?"
```

---

## 4. GitHub Upload

### Step 4.1: Create GitHub Account
Visit: https://github.com/signup

### Step 4.2: Create New Repository
1. Go to https://github.com/new
2. **Repository name:** `Khetishayak`
3. **Description:** Smart Agriculture AI Chatbot for Indian Farmers
4. **Visibility:** Public (for open source) or Private
5. **Initialize with README:** No (we already have one)
6. Click **Create repository**

### Step 4.3: Setup Git Locally
```bash
cd Khetishayak

# Initialize git
git init

# Add all files
git add .

# Create first commit
git commit -m "Initial commit: Khetishayak - Agriculture AI Chatbot v1.0.0"

# Add remote repository
git remote add origin https://github.com/yourusername/Khetishayak.git

# Rename branch to main (if needed)
git branch -M main

# Push to GitHub
git push -u origin main
```

### Step 4.4: Enter GitHub Credentials
When prompted:
- **Username:** Your GitHub username
- **Password:** Your GitHub personal access token (get from https://github.com/settings/tokens)

### Step 4.5: Verify Upload
Visit: `https://github.com/yourusername/Khetishayak`

You should see all files uploaded!

---

## 5. Deployment Options

### OPTION A: Heroku (Recommended for Beginners)

#### Step A.1: Create Heroku Account
Visit: https://www.heroku.com/

#### Step A.2: Install Heroku CLI
**Windows:**
```bash
choco install heroku-cli
```

**Linux/Mac:**
```bash
curl https://cli.heroku.com/install.sh | sh
```

**Verify:**
```bash
heroku --version
```

#### Step A.3: Create Files in Project Root

**File 1: Procfile**
```
web: gunicorn app:app
```

**File 2: runtime.txt**
```
python-3.10.13
```

#### Step A.4: Update requirements.txt
```bash
pip install gunicorn
pip freeze > requirements.txt
```

#### Step A.5: Deploy
```bash
# Login to Heroku
heroku login

# Create app
heroku create khetishayak-app

# Set environment variables
heroku config:set hugging_face=YOUR_TOKEN
heroku config:set open_ai_key=YOUR_KEY
heroku config:set openweather_api_key=demo

# Deploy
git push heroku main

# View logs
heroku logs --tail
```

**Access at:** https://khetishayak-app.herokuapp.com

### OPTION B: AWS EC2

#### Step B.1: Create EC2 Instance
1. Go to AWS Console: https://console.aws.amazon.com/
2. Create Ubuntu 22.04 instance
3. Create key pair, download `.pem` file
4. Create security group allowing ports 80, 443, 22

#### Step B.2: Connect to Server
```bash
chmod 400 your-key.pem
ssh -i your-key.pem ubuntu@YOUR_INSTANCE_IP
```

#### Step B.3: Install Dependencies
```bash
sudo apt update
sudo apt install -y python3-pip python3-venv git nginx supervisor
```

#### Step B.4: Clone Repository
```bash
cd /home/ubuntu
git clone https://github.com/yourusername/Khetishayak.git
cd Khetishayak
```

#### Step B.5: Setup Python Environment
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pip install gunicorn
```

#### Step B.6: Configure Environment
```bash
nano .env
# Add your API keys
```

#### Step B.7: Create Supervisor Config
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
environment=PATH="/home/ubuntu/Khetishayak/venv/bin"
```

#### Step B.8: Setup Nginx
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
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

#### Step B.9: Enable and Start Services
```bash
sudo ln -s /etc/nginx/sites-available/khetishayak /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx

sudo supervisorctl reread
sudo supervisorctl update
sudo supervisorctl start khetishayak
```

**Access at:** http://your-domain.com

### OPTION C: Docker (Advanced)

#### Step C.1: Install Docker
Visit: https://docs.docker.com/get-docker/

#### Step C.2: Build Docker Image
```bash
docker build -t khetishayak .
```

#### Step C.3: Run Container
```bash
docker run -d \
  -p 5000:5000 \
  -e hugging_face=YOUR_TOKEN \
  -e open_ai_key=YOUR_KEY \
  --name khetishayak-app \
  khetishayak
```

#### Step C.4: Verify
```bash
docker ps
curl http://localhost:5000/api/health
```

---

## Complete File Checklist for GitHub

### Must Include ✓
- [ ] `app.py`
- [ ] `requirements.txt`
- [ ] `README.md`
- [ ] `.gitignore`
- [ ] `Procfile`
- [ ] `runtime.txt`
- [ ] `Dockerfile`
- [ ] `docker-compose.yml`
- [ ] `/ml_models/` folder
- [ ] `/services/` folder
- [ ] `/utils/` folder
- [ ] `/data/` folder
- [ ] `/templates/` folder
- [ ] `/static/` folder (empty subdirs OK)

### Must NOT Include ✗
- [ ] `.env` (API keys!)
- [ ] `venv/` folder
- [ ] `__pycache__/` folder
- [ ] `agriculture.db` (runtime file)
- [ ] `*.pyc` files
- [ ] `/uploads/` folder (except .gitkeep)

---

## Troubleshooting

### Error: "ModuleNotFoundError: No module named 'flask'"
**Solution:**
```bash
pip install flask
# Or reinstall all:
pip install -r requirements.txt
```

### Error: "API key not found"
**Solution:** Check `.env` file exists and has correct format:
```
hugging_face=hf_...
open_ai_key=sk-proj-...
```

### Error: "Port 5000 already in use"
**Windows:**
```bash
netstat -ano | findstr :5000
taskkill /PID 1234 /F
```

**Linux/Mac:**
```bash
lsof -i :5000
kill -9 1234
```

### Error: "Database is locked"
**Solution:**
```bash
rm agriculture.db
python app.py
```

---

## Quick Reference

### Commands
```bash
# Virtual environment
python -m venv venv          # Create
source venv/bin/activate     # Activate (Linux/Mac)
venv\Scripts\activate        # Activate (Windows)
deactivate                   # Deactivate

# Dependencies
pip install -r requirements.txt  # Install
pip freeze > requirements.txt    # Update

# Git
git add .                    # Stage files
git commit -m "message"      # Commit
git push origin main         # Push to GitHub

# Flask
python app.py               # Run server
```

### Test Locations
- Web Interface: http://localhost:5000
- API Health: http://localhost:5000/api/health
- Database: agriculture.db (in project root)

---

## Success Checklist

✅ Virtual environment created and activated  
✅ Dependencies installed successfully  
✅ API keys configured in `.env`  
✅ Flask server running on localhost:5000  
✅ API endpoints responding correctly  
✅ Files committed to GitHub  
✅ Application deployed to Heroku/AWS/Docker  

---

## Next Steps

1. **Customize UI** - Update `/templates/index.html` with your branding
2. **Add more crops** - Expand `/data/crop_database.json`
3. **Improve ML models** - Train with real agricultural data
4. **Mobile app** - Build React Native/Flutter frontend
5. **Monitoring** - Setup error logging and analytics

---

## Support & Documentation

- **Documentation:** See `README.md` and `IMPLEMENTATION_SUMMARY.md`
- **Issues:** Report on GitHub Issues
- **Contact:** omveer.ahirwar@example.com

---

**Made with ❤️ for Indian Farmers**  
**Khetishayak - Empowering Agriculture with AI**

---

*Last Updated: May 16, 2026*  
*Version: 1.0.0*  
*Author: omveer ahirwar*
