import os
from pathlib import Path
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[1]
load_dotenv(ROOT / ".env")
APP_NAME = os.getenv("APP_NAME", "AI Phishing Detection Agent")
DATABASE_PATH = Path(os.getenv("DATABASE_PATH", str(ROOT / "data/scans.db")))
MODEL_PATH = Path(os.getenv("MODEL_PATH", str(ROOT / "models/phishing_model.joblib")))
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY", "")
OPENROUTER_MODEL = os.getenv("OPENROUTER_MODEL", "openai/gpt-4o-mini")
OPENROUTER_BASE_URL = os.getenv("OPENROUTER_BASE_URL", "https://openrouter.ai/api/v1")
