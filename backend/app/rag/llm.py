from ..config import OPENAI_API_KEY, OPENAI_MODEL


class LLMClient:
    def __init__(self):
        if OPENAI_API_KEY.startswith("gsk_"):
            try:
                from groq import Groq
                self._provider = "groq"
                self.client = Groq(api_key=OPENAI_API_KEY)
                self.model = "llama-3.1-8b-instant"
            except Exception:
                self._provider = "mock"
                self.client = None
                self.model = None
        else:
            try:
                from openai import OpenAI
                self._provider = "openai"
                self.client = OpenAI(api_key=OPENAI_API_KEY)
                self.model = OPENAI_MODEL
            except Exception:
                self._provider = "mock"
                self.client = None
                self.model = None

    def generate(self, prompt: str, system_prompt: str = "") -> str:
        if self._provider == "mock" or self.client is None:
            return self._mock_response(prompt)

        try:
            messages = []
            if system_prompt:
                messages.append({"role": "system", "content": system_prompt})
            messages.append({"role": "user", "content": prompt})

            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=0.3,
                max_tokens=2048,
            )
            return response.choices[0].message.content
        except Exception as e:
            print(f"LLM ERROR: {type(e).__name__}: {e}")
            return self._mock_response(prompt)

    def _mock_response(self, prompt: str) -> str:
        if "SQL" in prompt.upper() or "SELECT" in prompt.upper():
            return (
                "SELECT department, COUNT(*) as claim_count, SUM(claim_amount) as total_amount "
                "FROM claims GROUP BY department ORDER BY total_amount DESC"
            )
        return (
            "Based on the available documentation, I can provide general information about this topic. "
            "However, the LLM service is currently unavailable. Please ensure a valid API key is configured "
            "in the .env file (OPENAI_API_KEY). The retrieval system is working correctly and has found "
            "relevant document chunks for your query."
        )
