from __future__ import annotations

import re
from pathlib import Path
from typing import List, Tuple

from agents.planner import planner_agent
from agents.backend import backend_agent
from agents.frontend import frontend_agent
from agents.devops import devops_agent
from agents.validator import validator_agent
from file_writer import create_folder, write_file

GENERATED_ROOT = "generated_app"


def _extract_file_sections(output: str) -> List[Tuple[str, str]]:
    pattern = re.compile(
        r"^===FILE:\s*(.+?)===\s*$\n(.*?)(?=^===FILE:\s*.+?===\s*$|\Z)",
        re.MULTILINE | re.DOTALL,
    )
    sections = []
    for match in pattern.finditer(output):
        path = match.group(1).strip()
        content = match.group(2).strip("\n")
        sections.append((path, content))
    return sections


def _write_sectioned_output(output: str) -> List[Path]:
    sections = _extract_file_sections(output)
    if not sections:
        raise ValueError("No file sections were found in the generated output.")

    written_files: List[Path] = []
    for relative_path, content in sections:
        written_files.append(write_file(relative_path, content))
    return written_files


def run_pipeline(user_input: str) -> str:
    create_folder(GENERATED_ROOT)

    print("🔹 Planner...")
    plan = planner_agent(user_input)

    print("\n🔹 Backend...")
    backend = backend_agent(plan)
    _write_sectioned_output(backend)

    print("\n🔹 Frontend...")
    frontend = frontend_agent(plan)
    _write_sectioned_output(frontend)

    print("\n🔹 DevOps...")
    devops = devops_agent(plan)
    _write_sectioned_output(devops)

    print("\n🔹 Validator...")
    final_review = validator_agent(plan, backend, frontend, devops)
    _write_sectioned_output(final_review)

    return f"Generated project files written to ./{GENERATED_ROOT}"
