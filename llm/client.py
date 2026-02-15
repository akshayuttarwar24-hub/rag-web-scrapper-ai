from google import genai
from config import GEMINI_API_KEY, DEFAULT_GEMINI_MODEL, MAX_RETRIES, RETRY_DELAY

class GeminiClient:
    def __init__(self, model_name: str = DEFAULT_GEMINI_MODEL, max_retries=MAX_RETRIES, retry_delay=RETRY_DELAY):
        self.model_name = model_name
        self.max_retries = max_retries
        self.retry_delay = retry_delay
        self.client = genai.Client(api_key=GEMINI_API_KEY)

    def call(self, prompt: str) -> str:
        for attempt in range(self.max_retries):
            try:
                response = self.client.models.generate_content(
                    model= self.model_name,
                    contents=prompt
                )

                if response and response.text:
                    return response.text.strip()
                else:
                    raise ValueError("Empty response from Gemini")
            except Exception as e:
                print(f"Error calling Gemini API: {e}")
                if attempt < self.max_retries - 1:
                    time.sleep(self.retry_delay)
                else:
                    raise Exception(f"Failed to call Gemini API after {self.max_retries} retries")