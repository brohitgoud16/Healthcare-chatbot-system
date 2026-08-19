# Healthcare Chatbot System — Academic Project Report

## 1. Abstract
CareConnect is a web-based healthcare support chatbot designed as an academic prototype for 24/7 patient-support conversations. It demonstrates structured text and voice-oriented interaction flows, intent detection, response coverage, and safety-oriented escalation.

## 2. Problem Statement
Patients often need quick access to basic information such as appointment procedures, hospital services, timings, and general health guidance. Hospital staff also benefit from predictable conversational flows that reduce repetitive informational requests.

## 3. Objectives
1. Build a simple patient-support chatbot.
2. Support text interaction.
3. Provide voice input and spoken responses where browser APIs are available.
4. Map common patient intents to structured responses.
5. Identify urgent situations and direct users to emergency care.
6. Demonstrate a clear interaction journey for an academic project.

## 4. Stakeholders
### Patients
- Need quick, understandable information.
- Need simple navigation.
- Need clear escalation when a situation may be urgent.

### Hospital Staff
- Need consistent answers to common questions.
- Need reduced repetition for basic information.
- Need clearly defined response boundaries.

## 5. Conversation Flow

```text
User
  |
  v
Enter text / speak
  |
  v
Normalize input
  |
  v
Emergency check
  |---- Yes ---> Urgent-care guidance
  |
  No
  |
  v
Intent / symptom detection
  |
  +--> Appointment
  +--> Medication
  +--> Hospital services
  +--> Timings
  +--> Symptom guidance
  +--> Greeting / thanks
  |
  v
Response
  |
  v
Optional text-to-speech
```

## 6. Response Coverage
The prototype covers:
- greetings
- appointments
- medicines and reminders
- hospital services
- hospital timings
- common symptom guidance
- emergency escalation
- unknown queries

## 7. Technology Stack
- Python
- Flask
- HTML5
- CSS3
- JavaScript
- Browser Web Speech API
- pytest

## 8. System Modules
### Chat UI
Provides the patient-facing conversation interface.

### Intent Detector
Uses transparent keyword matching so the logic is easy to understand and explain during a viva.

### Response Engine
Maps recognized intents to predefined safe responses.

### Voice Layer
Uses browser speech recognition for voice input and speech synthesis for spoken responses.

### Safety Layer
Checks emergency phrases before normal intent matching.

## 9. Limitations
- This is not a clinical diagnosis system.
- The knowledge base is intentionally small.
- It does not connect to a real hospital database.
- It does not create real appointments.
- Voice support depends on browser capabilities.

## 10. Future Enhancements
- Connect to a hospital appointment API.
- Add authentication for staff.
- Add multilingual support.
- Add a database for conversation analytics.
- Add a larger verified healthcare knowledge base.
- Add human-agent handoff.
- Add role-based hospital staff dashboards.

## 11. Viva Explanation
**What is the project?**
It is a healthcare support chatbot that handles common patient questions through structured conversational flows.

**Why did you use Flask?**
Flask is lightweight and easy to use for connecting a Python chatbot backend with a web interface.

**How does intent detection work?**
The system normalizes the user's message and checks it against predefined keywords and symptom terms.

**How do you handle emergencies?**
Emergency phrases are checked before other intents. When detected, the chatbot tells the user to seek urgent professional care instead of trying to diagnose them.

**How is voice implemented?**
The browser's Web Speech API captures speech, sends the resulting text to the chatbot, and speech synthesis can read the response aloud.

## 12. Academic Disclaimer
This prototype is for educational demonstration only and is not intended for medical diagnosis, treatment, or emergency response.
