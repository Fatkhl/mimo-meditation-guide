"""Tests for MeditationGuideEngine."""
import pytest
from src.core.engine import MeditationGuideEngine, MeditationRequest
from src.utils.helpers import mood_emoji, stress_level_label, get_time_of_day

class TestMeditationGuideEngine:
    def setup_method(self):
        self.engine = MeditationGuideEngine(api_key="test-key")

    def test_build_prompt(self):
        data = MeditationRequest(mood="stressed", stress_level=7, duration=15)
        prompt = self.engine._build_user_prompt(data)
        assert "stressed" in prompt
        assert "7" in prompt
        assert "15" in prompt

    def test_categorize_mood(self):
        assert self.engine._categorize_mood("happy") == "positive"
        assert self.engine._categorize_mood("anxious") == "negative"
        assert self.engine._categorize_mood("okay") == "neutral"

    def test_parse_response(self):
        raw = '{"meditation_script": "Breathe deeply...", "breathing_exercise": {"name": "Box Breathing"}, "affirmations": ["I am calm"], "mood_response": "Thank you"}'
        result = self.engine._parse_response(raw)
        assert "Breathe" in result["meditation_script"]
        assert len(result["affirmations"]) == 1

class TestHelpers:
    def test_mood_emoji(self):
        assert mood_emoji("happy") == "😊"
        assert mood_emoji("stressed") == "😫"
    def test_stress_label(self):
        assert "Low" in stress_level_label(2)
        assert "Very High" in stress_level_label(9)
    def test_time_of_day(self):
        assert get_time_of_day() in ["morning", "afternoon", "evening", "night"]
