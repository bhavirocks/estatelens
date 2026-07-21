import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
  PROJECT_NAME: str = "Real Estate Listing Fraud Detection API"
  VERSION: str = "1.0.0"
  DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite:///./fraud_detection.db")


settings = Settings()