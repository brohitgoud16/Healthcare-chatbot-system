import re
from .data import INTENTS, DEFAULT_RESPONSE, SYMPTOMS

def normalize(text):
    return re.sub(r"\s+", " ", text.lower().strip())

def detect_intent(text):
    text = normalize(text)

    # Emergency patterns are checked first.
    if any(k in text for k in INTENTS["emergency"]["keywords"]):
        return "emergency"

    for intent, item in INTENTS.items():
        if intent == "emergency":
            continue
        for keyword in item["keywords"]:
            if keyword in text:
                return intent

    for symptom in SYMPTOMS:
        if symptom in text:
            return "symptom"

    return "unknown"

def get_response(text):
    text = normalize(text)
    intent = detect_intent(text)

    if intent == "symptom":
        for symptom, response in SYMPTOMS.items():
            if symptom in text:
                return response

    if intent in INTENTS:
        return INTENTS[intent]["response"]

    return DEFAULT_RESPONSE
