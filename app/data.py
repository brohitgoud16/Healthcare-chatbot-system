INTENTS = {
    "greeting": {
        "keywords": ["hello", "hi", "hey", "good morning", "good evening"],
        "response": "Hello! I’m your healthcare support assistant. I can help with general health information, appointments, hospital services, and medication reminders."
    },
    "appointment": {
        "keywords": ["appointment", "book doctor", "schedule doctor", "doctor visit", "consultation"],
        "response": "For an appointment, please choose the required department and contact the hospital reception or booking desk. This prototype can guide you, but it does not create real appointments."
    },
    "medication": {
        "keywords": ["medicine", "medication", "tablet", "dose", "reminder", "prescription"],
        "response": "I can provide general medication-reminder guidance. Follow the prescription given by your doctor and do not change a dose without professional advice."
    },
    "hospital": {
        "keywords": ["hospital", "department", "services", "ward", "lab", "pharmacy"],
        "response": "Common hospital services include outpatient consultation, laboratory services, pharmacy, emergency care, and diagnostic services. Ask the hospital reception for current availability."
    },
    "hours": {
        "keywords": ["timing", "hours", "open", "opening", "working time", "when"],
        "response": "Hospital timings can vary by department. Please confirm the current schedule with the hospital reception."
    },
    "emergency": {
        "keywords": ["chest pain", "difficulty breathing", "cannot breathe", "severe bleeding", "unconscious", "stroke", "seizure"],
        "response": "This may require urgent medical attention. Please contact your local emergency service or go to the nearest emergency department immediately. Do not rely on this chatbot for emergency care."
    },
    "thanks": {
        "keywords": ["thanks", "thank you", "thx"],
        "response": "You’re welcome. Please seek professional medical advice whenever you are concerned about your health."
    }
}

DEFAULT_RESPONSE = (
    "I’m not fully sure how to help with that. I can assist with general information "
    "about appointments, medicines, hospital services, timings, and basic symptom guidance. "
    "For diagnosis or treatment decisions, please consult a qualified healthcare professional."
)

SYMPTOMS = {
    "fever": "Fever can have many causes. Rest, stay hydrated, and monitor your symptoms. If symptoms are severe, persistent, or concerning, contact a healthcare professional.",
    "headache": "Headaches can have many causes. Rest and hydration may help. Seek medical advice if the headache is severe, unusual, persistent, or accompanied by concerning symptoms.",
    "cough": "A cough can occur with several conditions. Stay hydrated and monitor symptoms. Seek medical advice if it is severe, persistent, or associated with breathing difficulty.",
    "cold": "For common cold symptoms, rest and fluids may help. Consult a healthcare professional if symptoms worsen or persist.",
    "stomach pain": "Stomach pain can have many causes. Avoid self-diagnosing. Seek medical advice if pain is severe, persistent, or associated with vomiting, bleeding, fever, or other concerning symptoms."
}
