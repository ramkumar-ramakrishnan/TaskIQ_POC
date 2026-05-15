import os
from pydantic_settings import BaseSettings
from dotenv import load_dotenv

load_dotenv()

class Settings(BaseSettings):
    DB_URL: str = os.getenv("DATABASE_URL", "mssql+aioodbc://...")
    REDIS_URL: str = os.getenv("REDIS_URL", "redis://localhost:6379")
    APP_TITLE: str = "TaskIQ POC"
    SMTP_HOST: str = os.getenv("SMTP_HOST")
    SMTP_PORT: int = os.getenv("SMTP_PORT")
    SMTP_USER: str = os.getenv("SMTP_USER")
    ALERT_RECIPIENT: str = os.getenv("SMTP_PASSWORD")
    SMTP_PASSWORD: str = os.getenv("ALERT_RECIPIENT")

settings = Settings()