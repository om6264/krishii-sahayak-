import sqlite3
import json
from datetime import datetime
from pathlib import Path

DB_PATH = "agriculture.db"

def init_database():
    """Initialize SQLite database with required tables."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # Chat history table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS chat_history (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_message TEXT NOT NULL,
        bot_response TEXT NOT NULL,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
    )
    """)

    # Disease detection history
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS disease_detections (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        image_name TEXT NOT NULL,
        disease_name TEXT NOT NULL,
        confidence REAL NOT NULL,
        treatment TEXT NOT NULL,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
    )
    """)

    # Crop recommendations
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS crop_recommendations (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        location TEXT NOT NULL,
        season TEXT NOT NULL,
        recommended_crops TEXT NOT NULL,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
    )
    """)

    # Weather alerts
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS weather_alerts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        location TEXT NOT NULL,
        alert_type TEXT NOT NULL,
        message TEXT NOT NULL,
        severity TEXT NOT NULL,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
    )
    """)

    # Yield predictions
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS yield_predictions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        crop_name TEXT NOT NULL,
        predicted_yield REAL NOT NULL,
        confidence REAL NOT NULL,
        input_data TEXT NOT NULL,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()
    print(f"[OK] Database initialized at {DB_PATH}")

def add_chat_record(user_message, bot_response):
    """Store chat interaction in database."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
    INSERT INTO chat_history (user_message, bot_response)
    VALUES (?, ?)
    """, (user_message, bot_response))
    conn.commit()
    conn.close()

def add_disease_detection(image_name, disease_name, confidence, treatment):
    """Store disease detection result."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
    INSERT INTO disease_detections (image_name, disease_name, confidence, treatment)
    VALUES (?, ?, ?, ?)
    """, (image_name, disease_name, confidence, json.dumps(treatment)))
    conn.commit()
    conn.close()

def add_crop_recommendation(location, season, crops):
    """Store crop recommendation."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
    INSERT INTO crop_recommendations (location, season, recommended_crops)
    VALUES (?, ?, ?)
    """, (location, season, json.dumps(crops)))
    conn.commit()
    conn.close()

def add_weather_alert(location, alert_type, message, severity):
    """Store weather alert."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
    INSERT INTO weather_alerts (location, alert_type, message, severity)
    VALUES (?, ?, ?, ?)
    """, (location, alert_type, message, severity))
    conn.commit()
    conn.close()

def add_yield_prediction(crop_name, predicted_yield, confidence, input_data):
    """Store yield prediction."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
    INSERT INTO yield_predictions (crop_name, predicted_yield, confidence, input_data)
    VALUES (?, ?, ?, ?)
    """, (crop_name, predicted_yield, confidence, json.dumps(input_data)))
    conn.commit()
    conn.close()

def get_recent_chat_history(limit=10):
    """Retrieve recent chat history."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute("""
    SELECT * FROM chat_history ORDER BY timestamp DESC LIMIT ?
    """, (limit,))
    records = cursor.fetchall()
    conn.close()
    return [dict(record) for record in records]

if __name__ == "__main__":
    init_database()
