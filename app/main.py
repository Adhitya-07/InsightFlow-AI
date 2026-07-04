print("Step 1: Program started")

import google.genai as genai
print("Step 2: Imported google.genai")

from app.config import GEMINI_API_KEY
print("Step 3: API key loaded")

client = genai.Client(api_key=GEMINI_API_KEY)
print("Step 4: Client created")

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="Say hello in one sentence."
)

print("Step 5: Response received")
print(response.text)