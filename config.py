from pathlib import Path
import os

BASE_DIR = Path(__file__).resolve().parent

class Config:
    SECRET_KEY = os.environ.get(
        "SECRET_KEY",
        "cyber-lab-v2-development-key-change-before-deployment"
    )

    DATABASE_PATH = BASE_DIR / "cyber_lab.db"

    DEBUG = False

    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"

    MAX_CONTENT_LENGTH = 16 * 1024 * 1024
