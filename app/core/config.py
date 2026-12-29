import os
from dotenv import load_dotenv
from pathlib import Path


BASE_DIR: Path = Path(__file__).resolve().parents[2]

load_dotenv(BASE_DIR / ".env")

class Config:
    SECRET_KEY: str = os.getenv("APP_SECRET_KEY", "abobora")
    DEBUG: bool = os.getenv("APP_DEBUG", "False").lower() == "true"
    DB_HOST: str = os.getenv("DB_HOST", "127.0.0.1")
    DB_USER: str = os.getenv("DB_USER", "finora")
    DB_PASSWORD: str = os.getenv("DB_PASSWORD", "pass")
    DB_NAME: str = os.getenv("DB_NAME", "finora")
    SQLALCHEMY_DATABASE_URI: str = f"mysql+pymysql://{DB_NAME}:{DB_PASSWORD}@{DB_HOST}/{DB_NAME}"
    SQLALCHEMY_TRACK_MODIFICATIONS = False