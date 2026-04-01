import os

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./data.db")
APP_PORT = int(os.getenv("APP_PORT", "8000"))
APP_HOST = os.getenv("APP_HOST", "0.0.0.0")
