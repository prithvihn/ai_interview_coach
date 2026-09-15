import os
from pydantic_settings import BaseSettings
from typing import List

# Resolve paths relative to this file
_THIS_DIR = os.path.dirname(os.path.abspath(__file__))
_BACKEND_DIR = os.path.dirname(_THIS_DIR)
_PROJECT_ROOT = os.path.dirname(_BACKEND_DIR)


class Settings(BaseSettings):
    # Groq API (OpenAI-compatible endpoint)
    GROQ_API_KEY: str = ""
    GROQ_BASE_URL: str = "https://api.groq.com/openai/v1"
    GROQ_MODEL: str = "openai/gpt-oss-20b"

    # CORS
    ALLOWED_ORIGINS: List[str] = ["http://localhost:3000", "http://localhost:5173"]

    # Data paths
    SESSIONS_DIR: str = os.path.join(_BACKEND_DIR, "data", "sessions")
    UPLOADS_DIR: str = os.path.join(_BACKEND_DIR, "data", "uploads")

    class Config:
        # Look for .env in project root first, then backend/
        env_file = (
            os.path.join(_PROJECT_ROOT, ".env"),
            os.path.join(_BACKEND_DIR, ".env"),
        )
        env_file_encoding = "utf-8"


settings = Settings()

