import os
from pydantic_settings import BaseSettings
from dotenv import load_dotenv

load_dotenv()

class Settings(BaseSettings):
    DB_URL: str = os.getenv("DATABASE_URL", "mssql+aioodbc://...")
    REDIS_URL: str = os.getenv("REDIS_URL", "redis://localhost:6379")
    APP_TITLE: str = "TaskIQ POC"

settings = Settings()