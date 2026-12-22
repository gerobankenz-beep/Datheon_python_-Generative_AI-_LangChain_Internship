import os

from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()

# Retrieve API key
api_key = os.getenv("GEMINI_API_KEY")

# Check API key
if not api_key:
    raise ValueError("Gemini API key not found!")

# Initialize Gemini client
client = genai.Client(api_key=api_key)

# Send a prompt to Gemini
response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents="Explain what Python is in three sentences."
)

# Display Gemini response
print(response.text)
