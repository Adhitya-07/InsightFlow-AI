import google.genai as genai

from app.config import GEMINI_API_KEY


class GeminiService:
    """
    Handles all communication with the Gemini API.
    """

    def __init__(self):
        self.client = genai.Client(api_key=GEMINI_API_KEY)

    def generate_response(self, prompt: str) -> str:
        response = self.client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

        return response.text