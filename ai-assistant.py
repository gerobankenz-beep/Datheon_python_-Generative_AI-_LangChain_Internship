import os

from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found!")

client = genai.Client(api_key=api_key)

print("=== Jeje AI assistant ===")
print("Type 'exit' or 'quit' to exit ")

while True:
    ask = input("Ask Jeje assistant: ")

    if ask.strip().lower() in ["exit", "quit"]:
        print("Goodbye! 👋👋👋👋👋")
        break

    if not ask.strip():
        continue

    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents = ask
    )
    print(f"\n{response.text}\n")