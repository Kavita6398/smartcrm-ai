



import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    APP_NAME = "SmartCRM AI"
    APP_VERSION = "1.0.0"

    GROQ_API_KEY =  os.getenv("GROQ_API_KEY")


    ZOHO_MCP_URL =  os.getenv("ZOHO_MCP_URL")

    APP_ENV = os.getenv("APP_ENV", "development")


settings = Settings()
