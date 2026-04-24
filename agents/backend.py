"""Backend agent powered by Groq."""

from __future__ import annotations

import logging

from agents.groq_client import chat_completion

logger = logging.getLogger(__name__)

__all__ = ["backend_agent"]

_SYSTEM_PROMPT = (
    "You are a senior backend engineer specializing in FastAPI, Pydantic, "
    "secure API design, and maintainable Python project structure."
)


def backend_agent(plan: str) -> str:
    """Convert a plan into a backend implementation guide."""
    plan_text = plan.strip()
    if not plan_text:
        raise ValueError("plan must not be empty.")

    user_prompt = (
        "Generate the backend for a runnable full-stack app.\n\n"
        "Hard requirements:\n"
        "- Output ONLY code and file markers.\n"
        "- Do not include explanations, markdown fences, or commentary.\n"
        "- Backend MUST use FastAPI.\n"
        "- Output exactly two file sections in this order:\n"
        "===FILE: generated_app/backend/main.py===\n"
        "<full contents of backend/main.py>\n"
        "===FILE: generated_app/backend/requirements.txt===\n"
        "<full contents of backend/requirements.txt>\n\n"
        "Code requirements for backend/main.py:\n"
        "- create app = FastAPI()\n"
        "- include at least /health and /employees endpoints\n"
        "- return JSON responses\n"
        "- include a simple in-memory employees dataset\n"
        "- include a startup-friendly uvicorn entry point\n"
        "- keep the file runnable as-is\n\n"
        "Code requirements for backend/requirements.txt:\n"
        "- include fastapi\n"
        "- include uvicorn[standard]\n"
        "- include pydantic\n"
        "- include python-dotenv\n\n"
        "Use the plan below only as a consistency reference.\n\n"
        f"Plan:\n{plan_text}"
    )

    logger.info("Generating backend code.")
    try:
        return chat_completion(_SYSTEM_PROMPT, user_prompt, temperature=0.2)
    except Exception as exc:
        logger.exception("Backend agent failed")
        return f"[ERROR] Backend agent failed: {exc}"
