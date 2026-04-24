"""Frontend agent powered by Groq."""

from __future__ import annotations

import logging

from agents.groq_client import chat_completion

logger = logging.getLogger(__name__)

__all__ = ["frontend_agent"]

_SYSTEM_PROMPT = (
    "You are a senior frontend engineer specializing in React component "
    "architecture, reusable UI patterns, accessibility, and maintainable app structure."
)


def frontend_agent(plan: str) -> str:
    """Convert a plan into a frontend implementation guide."""
    plan_text = plan.strip()
    if not plan_text:
        raise ValueError("plan must not be empty.")

    user_prompt = (
        "Generate the frontend for a runnable full-stack app.\n\n"
        "Hard requirements:\n"
        "- Output ONLY code and file markers.\n"
        "- Do not include explanations, markdown fences, or commentary.\n"
        "- Frontend MUST use React.\n"
        "- Output exactly two file sections in this order:\n"
        "===FILE: generated_app/frontend/package.json===\n"
        "<full contents of frontend/package.json>\n"
        "===FILE: generated_app/frontend/App.jsx===\n"
        "<full contents of frontend/App.jsx>\n\n"
        "Code requirements for frontend/package.json:\n"
        "- include react and react-dom dependencies\n"
        "- include a simple start script suitable for a React app\n"
        "- keep the package minimal and valid\n\n"
        "Code requirements for frontend/App.jsx:\n"
        "- create a React component that fetches employees from the backend API\n"
        "- call the backend at http://localhost:8000/employees\n"
        "- render a basic UI that lists employees\n"
        "- show loading and error states\n"
        "- keep the file self-contained and readable\n\n"
        "Use the plan below only as a consistency reference.\n\n"
        f"Plan:\n{plan_text}"
    )

    logger.info("Generating frontend code.")
    try:
        return chat_completion(_SYSTEM_PROMPT, user_prompt, temperature=0.2)
    except Exception as exc:
        logger.exception("Frontend agent failed")
        return f"[ERROR] Frontend agent failed: {exc}"
