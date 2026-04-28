# 📘 Campus LabOps AI Command Center

🧠 AI-powered Institutional Lab Scheduling & Automation System

---

## 🚀 Project Overview

Campus LabOps AI is an intelligent lab scheduling system built for IT training institutes.  
It allows users to check lab availability, detect scheduling conflicts, and book labs using natural language queries powered by an AI agent (Grok API / OpenAI-compatible).

Instead of manually managing schedules, users can simply type:

- “Is F1-Lab 3 free at 2pm Thursday?”
- “Book F2-Lab 5 on Friday at 3pm for ADSE AI Workshop”

The AI understands the request and automatically processes it.

---

## 🎯 Key Features

### 🧠 AI Agent
- Natural language understanding
- Intent detection (check / book)
- Structured JSON output generation

### 🏫 Institutional Structure
- 2 Floors (Floor 1 & Floor 2)
- 5 Labs per floor (10 total labs)
- Semester-based system:
  - CPISM
  - DISM
  - HDSE1
  - HDSE2
  - ADSE
  - ADSE2

### 📅 Smart Scheduling System
- Check lab availability
- Detect booking conflicts
- Suggest alternative labs automatically
- Book labs dynamically (updates CSV file in real-time)

### 🎨 Professional UI (Streamlit)
- Modern dashboard interface
- Live metrics (Total Labs, Bookings, Utilization)
- AI chat-style input system
- Live schedule viewer

### 🔄 Real-Time System
- Instant booking updates
- Live schedule refresh without restart

---

## 🛠️ Tech Stack

- Frontend: Streamlit  
- Backend: Python  
- AI Model: Grok API (OpenAI-compatible)  
- Data Storage: CSV (Mock Database)  
- Environment: python-dotenv  

---

## 📁 Project Structure

campus-labops-ai/
│
├── app.py               # Streamlit frontend
├── agent.py             # AI agent (Grok integration)
├── scheduler.py         # Scheduling logic
├── styles.py            # UI styling
├── lab_schedule.csv     # Mock database
├── .env                 # API key
├── requirements.txt     # Dependencies
└── README.md

---

## ⚙️ Installation Guide

### 1️⃣ Clone Repository
git clone https://github.com/your-username/campus-labops-ai.git
cd campus-labops-ai

### 2️⃣ Create Virtual Environment
python -m venv venv

Activate:
Windows:
venv\Scripts\activate

Mac/Linux:
source venv/bin/activate

### 3️⃣ Install Dependencies
pip install -r requirements.txt

### 4️⃣ Setup Environment Variables
Create .env file:

XAI_API_KEY=your_api_key_here

### 5️⃣ Run Application
streamlit run app.py

---

## 💡 Example Queries

- Is F1-Lab 3 free at 2pm Thursday?
- Is F2-Lab 2 available Friday 3pm?
- Book F1-Lab 3 on Thursday at 2pm for HDSE1 OOP Practice
- Reserve F2-Lab 5 Friday 3pm for ADSE AI Workshop
- Find me any free lab on Thursday at 2pm

---

## 🧠 System Workflow

1. User enters query  
2. AI extracts intent + schedule info  
3. System checks availability  
4. Response:
   - Available → booking confirmed  
   - Busy → alternatives shown  
5. CSV updated in real-time  

---

## 📊 Highlights

- Real-world institutional simulation
- AI automation system
- Conflict detection engine
- Smart scheduling assistant
- Live dashboard UI

---

## 🚀 Future Improvements

- Database upgrade (PostgreSQL)
- Login system (Admin/Student)
- Calendar UI
- WhatsApp/email notifications
- Voice assistant

---

## 🏆 Goal

To demonstrate Agentic AI in real-world automation systems.

---

## 👨‍💻 Author

Wa