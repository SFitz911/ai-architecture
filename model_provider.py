# model_provider.py
import os
from functools import lru_cache

from dotenv import load_dotenv
from google import genai

load_dotenv()

# gemini-2.5-flash is no longer offered to accounts created after its
# deprecation; the lesson documents this swap.
MODEL_ID = "gemini-3.6-flash"


@lru_cache
def get_client() -> genai.Client:
    return genai.Client()


def generate(prompt: str) -> str:
    response = get_client().models.generate_content(
        model=MODEL_ID,
        contents=prompt,
    )
    return response.text
