# config.py
import google.generativeai as genai
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Read API_key
api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    raise ValueError("❌ GOOGLE_API_KEY not found. Please add it to your .env file.")

# Configure Gemini
genai.configure(api_key=api_key)

# Create a model instance (Pro for higher quality)
model = genai.GenerativeModel("gemini-1.5-flash")
