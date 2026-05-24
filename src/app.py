"""
Flask web application for MiMo Meditation Guide.
"""

import asyncio
import os
from flask import Flask, render_template, request, jsonify
from src.core.engine import MeditationGuideEngine
from src.utils.helpers import get_time_of_day, format_meditation_session

app = Flask(__name__, template_folder="src/templates")
engine = MeditationGuideEngine()


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/generate", methods=["POST"])
def generate_meditation():
    data = request.get_json()
    if not data:
        return jsonify({"error": "Please provide your mood and preferences"}), 400

    loop = asyncio.new_event_loop()
    try:
        result = loop.run_until_complete(engine.process({
            "mood": data.get("mood", "neutral"),
            "stress_level": data.get("stress_level", 5),
            "duration": data.get("duration", 10),
            "type": data.get("type", "guided"),
            "experience": data.get("experience", "beginner"),
            "include_sleep_story": data.get("include_sleep_story", False),
            "include_affirmations": data.get("include_affirmations", True),
            "time_of_day": data.get("time_of_day", get_time_of_day()),
        }))
    finally:
        loop.close()

    return jsonify(result)


@app.route("/api/health", methods=["GET"])
def health_check():
    return jsonify({"status": "healthy", "service": "mimo-meditation-guide"})


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)
