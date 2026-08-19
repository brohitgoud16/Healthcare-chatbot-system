from app.chatbot import detect_intent, get_response

def test_greeting():
    assert detect_intent("Hello there") == "greeting"

def test_appointment():
    assert detect_intent("I need an appointment") == "appointment"

def test_symptom():
    assert detect_intent("I have a headache") == "symptom"

def test_emergency_priority():
    assert detect_intent("I have chest pain") == "emergency"

def test_unknown_response():
    response = get_response("Tell me something unrelated")
    assert "not fully sure" in response
