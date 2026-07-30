import os
from dotenv import load_dotenv
load_dotenv()
class Settings:
    GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
    MODEL_NAME = "gemini-3.5-flash-lite"
    TEMPERATURE = 0.3
    MAX_OUTPUT_TOKENS = 1024
    APP_NAME = "Context-Aware Insurance Assistant"
    APP_VERSION = "1.0.0"
    DEBUG = True