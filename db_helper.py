import os
import json
import sqlite3
from datetime import datetime
from dotenv import load_dotenv

# Path for files (2)
BASE_DIR = r"C:\Users\codeg\OneDrive\Desktop\files (2)"
DB_PATH = os.path.join(BASE_DIR, "videos.db")
load_dotenv(os.path.join(BASE_DIR, "backend", ".env"))

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS videos (
            video_id TEXT PRIMARY KEY,
            filename TEXT,
            filepath TEXT,
            duration INTEGER,
            report_json TEXT,
            processed_at TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

def save_video_data(data: dict):
    init_db()
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    report_json = json.dumps(data.get("report", {}))
    processed_at = datetime.now().isoformat()
    
    cursor.execute('''
        INSERT OR REPLACE INTO videos (video_id, filename, filepath, duration, report_json, processed_at)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (data["video_id"], data["filename"], data["filepath"], data.get("duration", 0), report_json, processed_at))
    conn.commit()
    conn.close()

    # Save to Local Files
    reports_dir = os.path.join(BASE_DIR, "reports")
    os.makedirs(reports_dir, exist_ok=True)
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    session_dir = os.path.join(reports_dir, f"Transcription_{timestamp}")
    os.makedirs(session_dir, exist_ok=True)

    transcription_text = data.get("report", {}).get("transcription", "")
    with open(os.path.join(session_dir, "transcription.txt"), "w", encoding="utf-8") as f:
        f.write(transcription_text)

    # Google Drive Backup
    drive_path = os.getenv("GOOGLE_DRIVE_PATH")
    if drive_path and os.path.exists(drive_path):
        try:
            drive_session_dir = os.path.join(drive_path, "Gemini_Transcriptions", f"Session_{timestamp}")
            os.makedirs(drive_session_dir, exist_ok=True)
            with open(os.path.join(drive_session_dir, "transcription.txt"), "w", encoding="utf-8") as f:
                f.write(transcription_text)
        except: pass
