
import os
from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
model = os.getenv("GEMINI_MODEL", "gemini-2.5-flash-lite")

if not api_key:
    print("Gemini API key not found in .env")

else:
    try:
        client = genai.Client(api_key=api_key)

        response = client.models.generate_content(
            model=model,
            contents="Say: Gemini connection successful!"
        )

        print("Gemini Response:")
        print(response.text)

    except Exception as e:
        print("Gemini connection failed:")
        print(e)
