# 🎥 AI-VIDEO-TO-TEXT

![AI Video Transcription Hero](assets/hero.png)

<p align="center">
  <a href="PROJECT_SPECIFICATION.md"><b>📄 View Project Specification (Architecture & Workflow)</b></a>
</p>

<p align="center">
  <img src="assets/animation.svg" width="600" alt="AI Processing Animation">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/AI-Gemini%202.0%20Flash-blueviolet?style=for-the-badge&logo=google-gemini" alt="Gemini">
  <img src="https://img.shields.io/badge/Backend-FastAPI-009688?style=for-the-badge&logo=fastapi" alt="FastAPI">
  <img src="https://img.shields.io/badge/Frontend-Vanilla%20JS-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black" alt="JS">
  <img src="https://img.shields.io/badge/Processing-FFmpeg-0078D4?style=for-the-badge&logo=ffmpeg" alt="FFmpeg">
</p>

---

## ✨ Overview

**AI-VIDEO-TO-TEXT** is a premium, high-performance web application designed to extract and transcribe instructional content from video recordings. Powered by **Gemini 2.0 Flash**, it features a specialized **Lecturer Focus** algorithm that intelligently filters out background noise, student chatter, and interruptions to deliver clean, timestamped transcriptions.

## 🚀 Key Features

-   **🧠 Intelligent Transcription**: Leverages Gemini 2.0 Flash for high-accuracy speech-to-text.
-   **👨‍🏫 Lecturer Focus**: Advanced prompting to isolate the primary speaker and ignore environmental noise.
-   **⏱️ Precision Timestamps**: Automatically generates [HH:MM:SS] timestamps for easy navigation.
-   **💎 Glassmorphic UI**: A stunning, modern interface with real-time processing feedback.
-   **📥 Instant Export**: Download your transcriptions as clean `.txt` files with one click.
-   **⚡ High Speed**: Optimized FFmpeg pipeline for rapid audio extraction.

## 🛠️ Tech Stack

-   **Frontend**: HTML5, Vanilla CSS (Glassmorphism), JavaScript.
-   **Backend**: Python, FastAPI, Uvicorn.
-   **AI Engine**: Google Gemini 2.0 Flash.
-   **Media Engine**: FFmpeg for high-fidelity audio extraction.

## 📦 Installation

### Prerequisites
-   Python 3.10+
-   FFmpeg installed and in your system PATH.
-   A Google Gemini API Key.

### Setup

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/your-repo/AI-VIDEO-TO-TEXT.git
    cd AI-VIDEO-TO-TEXT
    ```

2.  **Install dependencies**:
    ```bash
    pip install fastapi uvicorn google-genai python-dotenv
    ```

3.  **Configure Environment**:
    Create a `.env` file in the `backend/` directory:
    ```env
    GEMINI_API_KEY=your_api_key_here
    ```

4.  **Run the Application**:
    ```bash
    python backend/main.py
    ```
    The app will be available at `http://localhost:8008`.

## 📖 Usage

1.  Open the application in your browser.
2.  Drag and drop your video file into the purple glow zone.
3.  Wait for the AI to process the recording (progress bar will update).
4.  View the timestamped transcription and click **Download TXT** to save.

---

<p align="center">
  Built with ❤️ by the AI-VIDEO-TO-TEXT Team
</p>
