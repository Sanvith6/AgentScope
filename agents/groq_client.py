"""Groq-based completion utility for all agents."""

from __future__ import annotations

import logging
import os
from functools import lru_cache

from dotenv import load_dotenv
from groq import Groq

logger = logging.getLogger(__name__)

MODEL_NAME = "llama-3.1-8b-instant"

# Load environment variables from .env as early as possible.
load_dotenv()


@lru_cache(maxsize=1)
def get_client() -> Groq:
    """Create a cached Groq client using GROQ_API_KEY from the environment."""
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise RuntimeError(
            "GROQ_API_KEY is not set. Add it to your .env file before running the app."
        )
    return Groq(api_key=api_key)


def chat_completion(
    system_prompt: str,
    user_prompt: str,
    *,
    temperature: float = 0.2,
) -> str:
    """Run a Groq chat completion and return clean plain-text output."""
    if not system_prompt or not system_prompt.strip():
        raise ValueError("system_prompt must not be empty.")
    if not user_prompt or not user_prompt.strip():
        raise ValueError("user_prompt must not be empty.")

    try:
        client = get_client()
        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[
                {"role": "system", "content": system_prompt.strip()},
                {"role": "user", "content": user_prompt.strip()},
            ],
            temperature=temperature,
        )

        content = ""
        if response.choices:
            message = response.choices[0].message
            content = getattr(message, "content", "") or ""

        content = content.strip()
        if not content:
            return "[ERROR] Groq API returned empty content."

        return content

    except Exception as exc:
        logger.exception("Groq API failed")
        return f"[ERROR] Groq API failed: {exc}"
