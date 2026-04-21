import os
import subprocess
import uuid
import json
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from dotenv import load_dotenv
import traceback

from google import genai
from google.genai import types
from pydantic import BaseModel

# Define paths for "files (2)"
BASE_DIR = r"C:\Users\codeg\OneDrive\Desktop\files (2)"
ENV_PATH = os.path.join(BASE_DIR, "backend", ".env")
UPLOAD_DIR = os.path.join(BASE_DIR, "uploads")
FRONTEND_DIR = os.path.join(BASE_DIR, "frontend")

os.makedirs(UPLOAD_DIR, exist_ok=True)
load_dotenv(ENV_PATH, override=True)

class AnalysisReport(BaseModel):
    transcription: str

# Configure Client
api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

def extract_audio(video_path, audio_path):
    print(f"--- Extracting audio...")
    command = ["ffmpeg", "-i", video_path, "-vn", "-acodec", "libmp3lame", "-q:a", "2", audio_path, "-y"]
    subprocess.run(command, check=True, capture_output=True)

async def process_with_gemini(audio_path):
    print("--- Uploading to Gemini...")
    audio_file = client.files.upload(file=audio_path)
    
    prompt = """
    TASK: Transcribe this audio.
    FOCUS: Exclusively the primary lecturer. 
    INSTRUCTIONS: Ignore students, chatter, background noise, and interruptions. 
    OUTPUT: Provide ONLY the text of what the lecturer said. Use timestamps in [HH:MM:SS] format for every paragraph.
    """
    
    try:
        response = client.models.generate_content(
            model='gemini-2.0-flash',
            contents=[prompt, audio_file],
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                response_schema=AnalysisReport,
            )
        )
        return json.loads(response.text)
    finally:
        client.files.delete(name=audio_file.name)

@app.post("/process")
async def process_video(file: UploadFile = File(...)):
    session_id = str(uuid.uuid4())
    video_path = os.path.join(UPLOAD_DIR, f"{session_id}_{file.filename}")
    audio_path = os.path.join(UPLOAD_DIR, f"{session_id}.mp3")
    
    try:
        with open(video_path, "wb") as buffer:
            content = await file.read()
            buffer.write(content)
        
        extract_audio(video_path, audio_path)
        result = await process_with_gemini(audio_path)
        return result
    except Exception as e:
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        if os.path.exists(video_path): os.remove(video_path)
        if os.path.exists(audio_path): os.remove(audio_path)

if os.path.exists(FRONTEND_DIR):
    app.mount("/", StaticFiles(directory=FRONTEND_DIR, html=True), name="frontend")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8008)
