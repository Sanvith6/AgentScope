"""Planner agent that turns a product idea into an implementation plan."""

from __future__ import annotations

import logging

from agents.groq_client import chat_completion

logger = logging.getLogger(__name__)

__all__ = ["planner_agent"]


_SYSTEM_PROMPT = (
    "You are a senior software architect creating a practical build plan for a "
    "Python full-stack app builder. Produce concise, actionable guidance only."
)


def planner_agent(user_input: str) -> str:
    """Convert a user request into a structured implementation plan."""
    request_text = user_input.strip()
    if not request_text:
        raise ValueError("user_input must not be empty.")

    user_prompt = (
        "Create a strict implementation plan for the application idea below.\n\n"
        "Rules:\n"
        "- Output plain text only.\n"
        "- Do not use markdown fences.\n"
        "- Do not include explanations outside the requested sections.\n"
        "- Use exactly these sections and keep the labels in lowercase:\n"
        "frontend:\n"
        "backend:\n"
        "database:\n"
        "devops:\n\n"
        "Hard requirements:\n"
        "- frontend must specify React.\n"
        "- backend must specify FastAPI.\n"
        "- devops must specify Docker.\n"
        "- database should match a typical FastAPI + React stack.\n"
        "- Be consistent with a runnable full-stack application.\n\n"
        f"Application idea:\n{request_text}"
    )

    logger.info("Generating implementation plan.")
    plan = chat_completion(_SYSTEM_PROMPT, user_prompt, temperature=0.2)
    logger.debug("Planner output generated with %d characters.", len(plan))
    return plan
