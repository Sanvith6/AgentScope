"""Smoke test for the multi-agent app builder."""

from __future__ import annotations

import logging

from orchestrator import run_pipeline


def main() -> None:
    """Run the pipeline with a sample application idea."""
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

    prompt = (
        "Build a task tracker web app with a React frontend, "
        "FastAPI backend, PostgreSQL database, user authentication, "
        "and Docker-based deployment."
    )
    print(run_pipeline(prompt))


if __name__ == "__main__":
    main()
