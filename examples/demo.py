"""Demo for MiMo Meditation Guide."""
import asyncio
from src.core.engine import MeditationGuideEngine

async def main():
    print("🧘 MiMo Meditation Guide — Demo")
    engine = MeditationGuideEngine(api_key="demo-key")
    result = await engine.process({"mood": "stressed", "stress_level": 7, "duration": 10, "type": "guided"})
    print(f"Mood: {result.get('mood')}")
    print(f"Script preview: {result.get('meditation_script', '')[:200]}...")
    print(f"Affirmations: {result.get('affirmations', [])}")

if __name__ == "__main__":
    asyncio.run(main())
