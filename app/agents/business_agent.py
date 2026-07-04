from app.services.gemini_service import GeminiService


class BusinessAgent:
    """
    Business AI Agent responsible for handling user queries.
    """

    def __init__(self):
        self.gemini = GeminiService()

    def ask(self, question: str) -> str:
        """
        Sends a business question to Gemini and returns the answer.
        """
        return self.gemini.generate_response(question)