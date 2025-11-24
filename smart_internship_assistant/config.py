import os
from dotenv import load_dotenv

# Load environment variables from .env (in project root)
load_dotenv()

# Gemini / ADK config
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

# Default Gemini model for ADK
# You can change this to any supported Gemini model if needed.
DEFAULT_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.0-flash")