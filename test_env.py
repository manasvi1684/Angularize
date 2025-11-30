import os
from dotenv import load_dotenv
from pathlib import Path

env_path = Path(__file__).resolve().parents[0] / ".env"
load_dotenv(dotenv_path=env_path, override=True)

print("OPENROUTER:", os.getenv("OPENROUTER_API_KEY"))
