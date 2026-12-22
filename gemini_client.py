import os
from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in environment variables.")

client = genai.Client(api_key = api_key)

def generate_structured_response(prompt, response_schema):

    config = types.GenerateContentConfig(
        response_mime_type="application/json",
        response_json_schema=response_schema
    )

    response = client.models.generate_content(
        model = "gemini-3.8-flash",
        contents = prompt,
        config = config
    )

    return response 