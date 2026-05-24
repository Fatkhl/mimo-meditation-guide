"""
MeditationGuideEngine — AI Meditation & Mental Health Guide powered by MiMo V2.5

Generates personalized meditation scripts, breathing exercises,
mood tracking, sleep stories, and affirmations.
"""

import os
import json
import logging
from typing import Dict, Any, List, Optional
from dataclasses import dataclass, field, asdict

import requests

logger = logging.getLogger(__name__)

SYSTEM_PROMPT = """You are a compassionate meditation and mental health guide AI.

Given the user's mood, stress level, and preferences, provide:

1. MEDITATION SCRIPT: A complete guided meditation script (appropriate for the duration)
   - Opening relaxation
   - Body scan or visualization
   - Mindfulness prompts
   - Gentle closing

2. BREATHING EXERCISE: A specific breathing technique tailored to their state:
   - 4-7-8 breathing for anxiety
   - Box breathing for focus
   - Deep belly breathing for relaxation
   - Energizing breath for fatigue

3. AFFIRMATIONS: 5 positive affirmations tailored to their current mood

4. SLEEP STORY (if requested): A calming bedtime story

5. MOOD ASSESSMENT: Empathetic response to their current emotional state

6. PROGRESS SUGGESTIONS: Tips for their meditation journey

Respond in structured JSON:
{
  "meditation_script": "full guided meditation text...",
  "breathing_exercise": {
    "name": "...",
    "technique": "...",
    "steps": ["step 1", "step 2"],
    "duration_minutes": N
  },
  "affirmations": ["affirmation 1", ...],
  "sleep_story": "optional calming story...",
  "mood_response": "empathetic response to their mood",
  "tips": ["tip 1", "tip 2"],
  "resources": ["resource 1", "resource 2"]
}
"""

# Mood categories
MOOD_CATEGORIES = {
    "positive": ["happy", "grateful", "excited", "calm", "content", "peaceful"],
    "negative": ["sad", "angry", "anxious", "stressed", "frustrated", "overwhelmed"],
    "neutral": ["okay", "fine", "neutral", "numb", "tired", "bored"],
}

# Meditation types
MEDITATION_TYPES = ["guided", "unguided", "breathing", "body_scan", "visualization", "loving_kindness", "sleep"]


@dataclass
class MeditationRequest:
    mood: str = "neutral"
    stress_level: int = 5  # 1-10
    duration: int = 10  # minutes
    meditation_type: str = "guided"
    experience: str = "beginner"  # beginner, intermediate, advanced
    include_sleep_story: bool = False
    include_affirmations: bool = True
    time_of_day: str = "any"  # morning, afternoon, evening, night


class MeditationGuideEngine:
    """AI-powered meditation guide engine using MiMo V2.5."""

    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.environ.get("MIMO_API_KEY", "")
        self.api_url = os.environ.get("MIMO_API_URL", "https://api.xiaomi.com/v1/chat/completions")
        self.model = os.environ.get("MIMO_MODEL", "MiMo-V2.5")

    def _categorize_mood(self, mood: str) -> str:
        mood_lower = mood.lower()
        for category, words in MOOD_CATEGORIES.items():
            if any(w in mood_lower for w in words):
                return category
        return "neutral"

    def _build_user_prompt(self, data: MeditationRequest) -> str:
        prompt = f"Current Mood: {data.mood}\n"
        prompt += f"Stress Level: {data.stress_level}/10\n"
        prompt += f"Duration: {data.duration} minutes\n"
        prompt += f"Type: {data.meditation_type}\n"
        prompt += f"Experience: {data.experience}\n"
        prompt += f"Time of Day: {data.time_of_day}\n"
        if data.include_sleep_story:
            prompt += "Please include a calming sleep story.\n"
        if data.include_affirmations:
            prompt += "Please include personalized affirmations.\n"
        return prompt

    def _parse_response(self, raw: str) -> Dict[str, Any]:
        try:
            json_start = raw.find('{')
            json_end = raw.rfind('}') + 1
            if json_start >= 0 and json_end > json_start:
                return json.loads(raw[json_start:json_end])
        except (json.JSONDecodeError, AttributeError):
            pass
        return {"meditation_script": raw[:2000], "breathing_exercise": {}, "affirmations": [], "mood_response": "Thank you for sharing.", "tips": []}

    def _generate_fallback(self, data: MeditationRequest) -> str:
        return json.dumps({
            "meditation_script": f"Welcome to your {data.duration}-minute {data.meditation_type} meditation.\n\nFind a comfortable position. Close your eyes gently.\n\nTake a deep breath in... and slowly release.\n\nFocus on the present moment. Let go of any tension.\n\nBreathe in peace... breathe out stress.\n\nContinue breathing deeply and naturally.\n\nFeel your body relaxing with each breath.\n\nWhen you're ready, gently open your eyes.\n\nNamaste. 🙏",
            "breathing_exercise": {"name": "Deep Belly Breathing", "steps": ["Inhale for 4 counts", "Hold for 4 counts", "Exhale for 6 counts"], "duration_minutes": 3},
            "affirmations": ["I am calm and at peace.", "I deserve rest and relaxation.", "I am strong and capable.", "Each breath brings me peace.", "I choose to let go of worry."],
            "mood_response": f"I hear that you're feeling {data.mood}. That's completely valid. Let's take this time to nurture yourself.",
            "tips": ["Practice daily for best results", "Start with shorter sessions", "Be gentle with yourself"]
        })

    async def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        data = MeditationRequest(
            mood=input_data.get("mood", "neutral"),
            stress_level=input_data.get("stress_level", 5),
            duration=input_data.get("duration", 10),
            meditation_type=input_data.get("type", "guided"),
            experience=input_data.get("experience", "beginner"),
            include_sleep_story=input_data.get("include_sleep_story", False),
            include_affirmations=input_data.get("include_affirmations", True),
            time_of_day=input_data.get("time_of_day", "any"),
        )

        user_prompt = self._build_user_prompt(data)

        try:
            response = requests.post(
                self.api_url,
                headers={"Authorization": f"Bearer {self.api_key}", "Content-Type": "application/json"},
                json={"model": self.model, "messages": [
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": user_prompt}
                ], "temperature": 0.7, "max_tokens": 2500},
                timeout=30,
            )
            response.raise_for_status()
            raw_content = response.json()["choices"][0]["message"]["content"]
        except requests.RequestException as e:
            logger.error("MiMo API call failed: %s", e)
            raw_content = self._generate_fallback(data)

        result = self._parse_response(raw_content)
        result["mood_category"] = self._categorize_mood(data.mood)
        result["mood"] = data.mood
        result["stress_level"] = data.stress_level
        return result
