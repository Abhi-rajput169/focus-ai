# Focus AI 😤🔥

## AI-Powered Productivity Monitoring System

Focus AI is a real-time AI productivity assistant that combines Computer Vision, behavioral tracking, and LLM-based reasoning to monitor user focus, detect distractions, and provide intelligent productivity feedback.

The system uses webcam-based monitoring to analyze user behavior such as:

* phone usage
* face presence
* focus duration
* distraction patterns

and generates AI-powered coaching feedback in real time.

---

# 🚀 Features

## ✅ Real-Time Webcam Monitoring

* Captures live webcam feed using OpenCV.

## ✅ Phone Detection

* Uses YOLOv8 object detection to detect mobile phone usage in real time.

## ✅ Face Detection

* Detects whether the user is present in front of the screen using MediaPipe.

## ✅ Productivity Tracking

Tracks:

* Focus Time
* Distraction Time
* Phone Usage Count
* Productivity Score

## ✅ AI Productivity Agent

* Analyzes productivity behavior
* Generates intelligent focus feedback
* Provides motivational suggestions

## ✅ Voice AI Feedback

* AI-generated responses are spoken using text-to-speech.

## ✅ LLM Integration

* Integrated OpenRouter API for real AI-generated coaching feedback and behavioral analysis.

## ✅ CSV Report Generation

* Automatically stores productivity reports for future analysis.

---

# 🧠 System Architecture

```text
Webcam
   ↓
Computer Vision Pipeline
   ↓
Face Detection + Phone Detection
   ↓
Behavior Tracking
   ↓
Productivity Engine
   ↓
LLM Analysis
   ↓
Voice AI Feedback
```

---

# 🛠️ Technologies Used

## Computer Vision

* OpenCV
* YOLOv8
* MediaPipe

## AI / LLM

* OpenRouter API
* LLM-based reasoning

## Backend

* Python

## Voice & Audio

* pyttsx3
* pygame

---

# 📂 Project Structure

```bash
FOCUS_AI/
│
├── backend/
│   ├── __init__.py
│   ├── phone_detection.py
│   ├── productivity_tracker.py
│   ├── report_saver.py
│   ├── focus_agent.py
│   ├── llm_agent.py
│   └── voice_agent.py
│
├── alerts/
├── data/
├── logs/
├── models/
│
├── test_llm.py
├── pyproject.toml
├── uv.lock
└── README.md
```

---

# ⚙️ Installation

## Clone Repository

```bash
git clone <your-repository-link>
cd FOCUS_AI
```

---

## Create Virtual Environment

```bash
uv venv
```

---

## Activate Environment

### Windows

```bash
.venv\Scripts\activate
```

---

## Install Dependencies

```bash
uv sync
```

---

# ▶️ Run Project

```bash
python -m backend.phone_detection
```

---

# 📊 Productivity Score Formula

Productivity score is calculated using:

(Focus Time / Total Active Time) × 100

Where:

* Focus Time = productive time without distractions
* Distraction Time = phone usage or absence

---

# 🔥 Current Capabilities

The system can currently:

* detect phone usage
* monitor user presence
* track productivity metrics
* generate AI-based productivity feedback
* provide voice coaching
* save productivity reports

---

# 🚀 Future Improvements

* Eye Tracking
* Attention Detection
* Chrome Extension
* Smart Study Planner
* Dashboard Analytics
* Multi-Agent AI System
* Personalized Productivity Coaching
* Long-Term Memory & Pattern Analysis

---

# 👨‍💻 Author

Abhishek Rajput
