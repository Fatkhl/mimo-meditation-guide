"""
Utility functions for the Meditation Guide.
"""

from typing import List, Dict
from datetime import datetime


def get_time_of_day() -> str:
    hour = datetime.now().hour
    if 5 <= hour < 12: return "morning"
    elif 12 <= hour < 17: return "afternoon"
    elif 17 <= hour < 21: return "evening"
    return "night"


def mood_emoji(mood: str) -> str:
    mood_map = {"happy": "😊", "sad": "😢", "anxious": "😰", "stressed": "😫",
                "angry": "😠", "calm": "😌", "grateful": "🙏", "neutral": "😐",
                "excited": "🤩", "tired": "😴"}
    for key, emoji in mood_map.items():
        if key in mood.lower():
            return emoji
    return "🧘"


def stress_level_label(level: int) -> str:
    if level <= 3: return "Low Stress 🟢"
    elif level <= 6: return "Moderate Stress 🟡"
    elif level <= 8: return "High Stress 🟠"
    return "Very High Stress 🔴"


def format_breathing_exercise(exercise: Dict) -> str:
    if not exercise: return ""
    lines = [f"🫁 {exercise.get('name', 'Breathing Exercise')}"]
    for i, step in enumerate(exercise.get("steps", []), 1):
        lines.append(f"  {i}. {step}")
    lines.append(f"  Duration: {exercise.get('duration_minutes', 3)} minutes")
    return "\n".join(lines)


def format_affirmations(affirmations: List[str]) -> str:
    if not affirmations: return ""
    lines = ["✨ Today's Affirmations:"]
    for a in affirmations:
        lines.append(f"  🌟 \"{a}\"")
    return "\n".join(lines)


def format_meditation_session(result: Dict) -> str:
    lines = ["🧘 Your Meditation Session", "=" * 40]
    lines.append(f"Mood: {mood_emoji(result.get('mood', ''))} {result.get('mood', 'N/A')}")
    lines.append(f"Stress: {stress_level_label(result.get('stress_level', 5))}")
    lines.append(f"\n📜 Script Preview:\n{result.get('meditation_script', '')[:300]}...")
    if result.get("breathing_exercise"):
        lines.append(f"\n{format_breathing_exercise(result['breathing_exercise'])}")
    if result.get("affirmations"):
        lines.append(f"\n{format_affirmations(result['affirmations'])}")
    return "\n".join(lines)
