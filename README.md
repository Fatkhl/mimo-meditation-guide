# 🧘 MiMo Meditation Guide

![Python](https://img.shields.io/badge/Python-3.11+-blue?logo=python)
![License](https://img.shields.io/badge/License-MIT-green)
![MiMo](https://img.shields.io/badge/AI-MiMo%20V2.5-orange)
![Flask](https://img.shields.io/badge/Web-Flask%203.0-red)

> 🧘 AI-powered Meditation & Mental Health Guide — personalized meditation scripts, breathing exercises, mood tracking, and sleep stories.

## 🚀 Quick Start

```bash
git clone https://github.com/Fatkhl/mimo-meditation-guide.git
cd mimo-meditation-guide
pip install -r requirements.txt
export MIMO_API_KEY="your-api-key"
python -m src.app
```

## 📖 Usage

```python
from src.core.engine import MeditationGuideEngine
engine = MeditationGuideEngine()
result = await engine.process({"mood": "stressed", "duration": 10, "type": "guided"})
```

## ⚙️ Configuration

| Variable | Description | Default |
|----------|-------------|---------|
| `MIMO_API_KEY` | MiMo API Key | — |
| `PORT` | Server port | 5000 |

## 📄 License

MIT License
