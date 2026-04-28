from dotenv import load_dotenv
import os

load_dotenv()

ENV = os.getenv("ENV", "DEV")

if ENV == "PROD":
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY_PROD")
else:
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY_DEV")