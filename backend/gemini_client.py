# backend/gemini_client.py

from google.genai import Client
from google.genai.types import GenerateContentConfig
import json

class GeminiClient:
    """
    Clean wrapper for Gemini 2.5 Flash using the official google-genai SDK.
    The backend expects a method generate_text(prompt), so we implement it.
    """

    def __init__(self, api_key: str, model: str = "gemini-2.5-flash"):
        self.client = Client(api_key=api_key)
        self.model = model

    def _extract_text(self, response):
        """
        Safely extract text from Gemini response.
        google-genai returns response.candidates[0].content.parts[*].text
        """
        try:
            if not response.candidates:
                return ""

            parts = response.candidates[0].content.parts
            output = ""

            for p in parts:
                text = getattr(p, "text", None)
                if text:
                    output += text

            return output.strip()

        except Exception as e:
            raise RuntimeError(f"Failed to extract text from Gemini response: {e}")

    def call(self, system_instruction: str, content_prompt: str, json_mode=False):
        """
        Unified call method (kept from your file).
        main.py uses generate_text(), not this directly.
        """
        try:
            config = GenerateContentConfig(
                system_instruction=system_instruction,
                response_mime_type="application/json" if json_mode else "text/plain",
            )

            response = self.client.models.generate_content(
                model=self.model,
                config=config,
                contents=content_prompt
            )

        except Exception as e:
            raise RuntimeError(f"Gemini API error: {e}")

        # Extract text safely
        output = self._extract_text(response)

        if json_mode:
            try:
                return json.loads(output)
            except Exception:
                raise ValueError(
                    "Gemini did not return valid JSON:\n\n" + output
                )

        return output

    # ----------------------------------------------------------------------
    # ✔ The backend relies on THIS method.
    # ✔ agent_integration.generate_files() calls send_prompt_fn(),
    #   and send_prompt_fn() uses: client.generate_text(prompt)
    # ----------------------------------------------------------------------
    def generate_text(self, prompt: str) -> str:
        """
        Simple helper used by backend/main.py.
        Sends the prompt directly as the model input.
        No separate system_instruction: our prompt already includes it.
        """
        return self.call(system_instruction="", content_prompt=prompt, json_mode=False)
