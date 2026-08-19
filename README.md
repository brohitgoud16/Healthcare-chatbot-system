# Healthcare Chatbot System

Academic Project (2023) — a beginner-friendly healthcare patient-support chatbot with text and voice-oriented conversation flows.

## Features
- 24/7 patient-support conversational interface
- Symptom guidance using a small, transparent rule-based knowledge base
- Appointment guidance
- Medication reminder guidance
- Hospital-services information
- Emergency escalation message for urgent symptoms
- Conversation history in the browser session
- Text-to-speech support using the browser Speech Synthesis API
- Voice input using the browser Web Speech API where supported
- Simple Flask web application
- Clean, responsive UI suitable for an academic demonstration

> **Important:** This is an academic prototype, not a medical diagnosis or emergency service. It should not replace a qualified healthcare professional.

## Project structure

```text
Healthcare_Chatbot_System/
├── app/
│   ├── __init__.py
│   ├── chatbot.py
│   ├── data.py
│   ├── routes.py
│   ├── templates/
│   │   └── index.html
│   └── static/
│       ├── style.css
│       └── app.js
├── data/
│   └── intents.json
├── docs/
│   └── PROJECT_REPORT.md
├── tests/
│   └── test_chatbot.py
├── requirements.txt
├── run.py
└── README.md
```

## Requirements
- Python 3.9+
- A modern browser such as Chrome or Edge

## Windows setup

Open PowerShell in the project folder:

```powershell
python -m venv venv
venv\Scripts\python.exe -m pip install -r requirements.txt
venv\Scripts\python.exe run.py
```

Using `venv\Scripts\python.exe` avoids PowerShell execution-policy issues with `Activate.ps1`.

Then open:

`http://127.0.0.1:5000`

## Run tests

```powershell
venv\Scripts\python.exe -m pytest
```

## Voice features
The microphone button uses the browser's Web Speech API. Browser support varies. Text-to-speech uses `speechSynthesis`.

## Academic scope
This project demonstrates:
- requirement gathering from patients and hospital staff
- conversation-flow design
- intent detection
- response coverage
- escalation handling
- text and voice interaction
- simple web application development

