"""
Suicidal Ideation Detection API Server
=======================================
Loads the trained .pkl model and exposes it as a REST API
that your TypeScript chatbot can call via HTTP.

Usage:
    pip install flask flask-cors
    python api_server.py

Endpoint:
    POST http://localhost:5000/analyze
    Body: { "text": "user message here" }
    Response: { "label": "Non-suicidal", "confidence": 0.9876, "risk_level": "low" }
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import torch
from transformers import AutoTokenizer, AutoModelForSequenceClassification

# ========================================
# CONFIG
# ========================================
MODEL_NAME = "prajjwal1/bert-tiny"
NUM_LABELS = 2
PKL_PATH = "out_model/final_model.pkl"
TOKENIZER_PATH = "out_model/final"
PORT = 5000

# ========================================
# LOAD MODEL (once at startup)
# ========================================
print("🔹 Loading model from .pkl...")
model = AutoModelForSequenceClassification.from_pretrained(MODEL_NAME, num_labels=NUM_LABELS)
model.load_state_dict(torch.load(PKL_PATH, map_location=torch.device("cpu")))
model.eval()
print("✅ Model loaded")

print("🔹 Loading tokenizer...")
tokenizer = AutoTokenizer.from_pretrained(TOKENIZER_PATH)
print("✅ Tokenizer loaded")

# ========================================
# PREDICTION FUNCTION
# ========================================
def analyze_text(text: str) -> dict:
    """Analyze a message for suicidal ideation."""
    inputs = tokenizer(text, return_tensors="pt", truncation=True, padding="max_length", max_length=128)
    with torch.no_grad():
        outputs = model(**inputs)

    probs = torch.softmax(outputs.logits, dim=-1)
    pred = torch.argmax(probs, dim=-1).item()
    confidence = probs[0][pred].item()

    labels = {0: "Non-suicidal", 1: "Suicidal ideation"}

    # Risk levels based on suicidal ideation probability
    suicidal_prob = probs[0][1].item()
    if suicidal_prob >= 0.8:
        risk_level = "high"
    elif suicidal_prob >= 0.5:
        risk_level = "medium"
    else:
        risk_level = "low"

    return {
        "label": labels[pred],
        "confidence": round(confidence, 4),
        "suicidal_probability": round(suicidal_prob, 4),
        "risk_level": risk_level,
    }

# ========================================
# FLASK API
# ========================================
app = Flask(__name__)
CORS(app)  # Allow requests from your TypeScript app

@app.route("/analyze", methods=["POST"])
def analyze():
    """
    POST /analyze
    Body: { "text": "some user message" }
    Returns: { "label", "confidence", "suicidal_probability", "risk_level" }
    """
    data = request.get_json()
    if not data or "text" not in data:
        return jsonify({"error": "Missing 'text' field in request body"}), 400

    text = data["text"]
    result = analyze_text(text)
    return jsonify(result)

@app.route("/health", methods=["GET"])
def health():
    """Health check endpoint."""
    return jsonify({"status": "ok", "model": MODEL_NAME})

if __name__ == "__main__":
    print(f"\n🚀 API server running at http://localhost:{PORT}")
    print(f"   POST http://localhost:{PORT}/analyze")
    print(f"   GET  http://localhost:{PORT}/health\n")
    app.run(host="0.0.0.0", port=PORT, debug=False)
