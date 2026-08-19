from flask import Blueprint, jsonify, render_template, request
from .chatbot import get_response, detect_intent

main = Blueprint("main", __name__)

@main.get("/")
def index():
    return render_template("index.html")

@main.post("/api/chat")
def chat():
    payload = request.get_json(silent=True) or {}
    message = str(payload.get("message", "")).strip()

    if not message:
        return jsonify({"error": "Please enter a message."}), 400

    return jsonify({
        "intent": detect_intent(message),
        "response": get_response(message)
    })
