"""Validator agent powered by Groq."""

from __future__ import annotations

import logging

from agents.groq_client import chat_completion

logger = logging.getLogger(__name__)

__all__ = ["validator_agent"]

_SYSTEM_PROMPT = (
    "You are a meticulous senior technical reviewer. Compare the plan with the "
    "generated backend, frontend, and DevOps outputs. Identify inconsistencies, "
    "tighten the design, and produce corrected final code only."
)


def validator_agent(plan: str, backend: str, frontend: str, devops: str) -> str:
    """Validate and reconcile all generated outputs."""
    plan_text = plan.strip()
    backend_text = backend.strip()
    frontend_text = frontend.strip()
    devops_text = devops.strip()

    if not plan_text:
        raise ValueError("plan must not be empty.")
    if not backend_text:
        raise ValueError("backend must not be empty.")
    if not frontend_text:
        raise ValueError("frontend must not be empty.")
    if not devops_text:
        raise ValueError("devops must not be empty.")

    user_prompt = (
        "Review the generated code outputs and return the final corrected files.\n\n"
        "Hard requirements:\n"
        "- Output ONLY code and file markers.\n"
        "- Do not include explanations, markdown fences, or commentary.\n"
        "- Keep the stack consistent: FastAPI backend, React frontend, Docker devops.\n"
        "- Return exactly these six file sections in this order:\n"
        "===FILE: generated_app/backend/main.py===\n"
        "<full contents of backend/main.py>\n"
        "===FILE: generated_app/backend/requirements.txt===\n"
        "<full contents of backend/requirements.txt>\n"
        "===FILE: generated_app/frontend/package.json===\n"
        "<full contents of frontend/package.json>\n"
        "===FILE: generated_app/frontend/App.jsx===\n"
        "<full contents of frontend/App.jsx>\n"
        "===FILE: generated_app/devops/Dockerfile===\n"
        "<full contents of devops/Dockerfile>\n"
        "===FILE: generated_app/devops/docker-compose.yml===\n"
        "<full contents of devops/docker-compose.yml>\n\n"
        "Use the existing outputs below as the source material, but fix any mismatches.\n\n"
        f"PLAN:\n{plan_text}\n\n"
        f"BACKEND:\n{backend_text}\n\n"
        f"FRONTEND:\n{frontend_text}\n\n"
        f"DEVOPS:\n{devops_text}"
    )

    logger.info("Generating validation review.")
    try:
        return chat_completion(_SYSTEM_PROMPT, user_prompt, temperature=0.2)
    except Exception as exc:
        logger.exception("Validator agent failed")
        return f"[ERROR] Validator agent failed: {exc}"
