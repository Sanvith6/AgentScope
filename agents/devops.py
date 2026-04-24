"""DevOps agent powered by Groq."""

from __future__ import annotations

import logging

from agents.groq_client import chat_completion

logger = logging.getLogger(__name__)

__all__ = ["devops_agent"]

_SYSTEM_PROMPT = (
    "You are a senior DevOps engineer focused on practical containerization, "
    "deployment, and CI/CD workflows for Python and React applications."
)


def devops_agent(plan: str) -> str:
    """Convert a plan into DevOps implementation guidance."""
    plan_text = plan.strip()
    if not plan_text:
        raise ValueError("plan must not be empty.")

    user_prompt = (
        "Generate the DevOps files for a runnable full-stack app.\n\n"
        "Hard requirements:\n"
        "- Output ONLY code and file markers.\n"
        "- Do not include explanations, markdown fences, or commentary.\n"
        "- The backend must run FastAPI on port 8000.\n"
        "- Output exactly two file sections in this order:\n"
        "===FILE: generated_app/devops/Dockerfile===\n"
        "<full contents of devops/Dockerfile>\n"
        "===FILE: generated_app/devops/docker-compose.yml===\n"
        "<full contents of devops/docker-compose.yml>\n\n"
        "Code requirements for devops/Dockerfile:\n"
        "- build the backend image\n"
        "- use python:3.11-slim or a similar modern Python base image\n"
        "- install backend requirements from backend/requirements.txt\n"
        "- copy backend/main.py into the image\n"
        "- expose port 8000\n"
        "- run uvicorn main:app --host 0.0.0.0 --port 8000\n\n"
        "Code requirements for devops/docker-compose.yml:\n"
        "- define a backend service and a frontend service\n"
        "- backend service must build from the generated_app root using devops/Dockerfile\n"
        "- backend service must map 8000:8000\n"
        "- frontend service must run the React app and map 3000:3000\n"
        "- frontend service must set REACT_APP_API_BASE_URL so the browser can reach the backend\n"
        "- keep the compose file valid and minimal\n\n"
        "Use the plan below only as a consistency reference.\n\n"
        f"Plan:\n{plan_text}"
    )

    logger.info("Generating DevOps code.")
    try:
        return chat_completion(_SYSTEM_PROMPT, user_prompt, temperature=0.2)
    except Exception as exc:
        logger.exception("DevOps agent failed")
        return f"[ERROR] DevOps agent failed: {exc}"
