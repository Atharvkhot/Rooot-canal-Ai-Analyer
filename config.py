"""
config.py
---------
Loads configuration from environment variables (.env) so we don't
hard-code secrets or paths in code.
"""
import os
from dotenv import load_dotenv

# Load .env file into os.environ
load_dotenv()

BASE_DIR = os.path.abspath(os.path.dirname(__file__))


class Config:
    # --- Flask core ---
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-change-me")

    # --- JWT ---
    JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY", "dev-jwt-secret-change-me")
    JWT_ACCESS_TOKEN_EXPIRES = 60 * 60 * 24  # 24 hours

    # --- Database ---
    # Default to a local SQLite file so beginners can run with zero setup.
    SQLALCHEMY_DATABASE_URI = os.getenv(
        "DATABASE_URL",
        f"sqlite:///{os.path.join(BASE_DIR, 'root_canal_ai.db')}",
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # --- File uploads ---
    MAX_CONTENT_LENGTH = int(os.getenv("MAX_CONTENT_LENGTH", 16 * 1024 * 1024))  # 16 MB
    UPLOAD_FOLDER = os.path.join(BASE_DIR, os.getenv("UPLOAD_FOLDER", "uploads"))
    PROCESSED_FOLDER = os.path.join(BASE_DIR, os.getenv("PROCESSED_FOLDER", "processed"))
    ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "bmp", "tif", "tiff"}

    # --- AI model ---
    MODEL_PATH = os.path.join(BASE_DIR, os.getenv("MODEL_PATH", "models/root_canal_cnn.h5"))
    CLASS_NAMES = ["Normal Tooth", "Infected Root", "Root Canal Required"]
    IMG_SIZE = 224  # CNN input size
