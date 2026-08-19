import sqlite3
from datetime import datetime
from src.config import DB_PATH

def init_db():
    """Initializes the SQLite database schema if it doesn't already exist."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS intrusion_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL,
            threat_type TEXT NOT NULL,
            confidence REAL NOT NULL,
            location_zone TEXT NOT NULL,
            image_path TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

def log_incident(threat_type: str, confidence: float, zone: str, image_path: str):
    """Records an intrusion event into the database."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO intrusion_logs (timestamp, threat_type, confidence, location_zone, image_path)
        VALUES (?, ?, ?, ?, ?)
    """, (
        datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        threat_type,
        float(confidence),
        zone,
        image_path
    ))
    conn.commit()
    conn.close()

def get_recent_alerts(limit: int = 10):
    """Retrieves the most recent intrusion incidents."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM intrusion_logs ORDER BY id DESC LIMIT ?", (limit,))
    rows = cursor.fetchall()
    conn.close()
    return rows