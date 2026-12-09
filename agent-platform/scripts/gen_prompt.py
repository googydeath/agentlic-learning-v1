"""Print a ready-to-paste code-generation prompt for any coding agent (Phase 0..15)."""

from __future__ import annotations

import sys

from agent_platform.config import REPO_ROOT


def main() -> int:
    if len(sys.argv) != 2 or not sys.argv[1].isdigit():
        print("Usage: python scripts/gen_prompt.py <phase_number 0..15>", file=sys.stderr)
        return 1

    phase = int(sys.argv[1])
    spec_path = REPO_ROOT / "specs" / f"phase-{phase:02d}.md"
    if not spec_path.exists():
        print(f"Spec not found: {spec_path}", file=sys.stderr)
        return 1

    spec_text = spec_path.read_text(encoding="utf-8")
    prompt = f"""You are implementing Phase {phase} of the `agent-platform` repo at `{REPO_ROOT}`.
Read the specification below carefully and generate all required code, tests, configs, and docs.

Rules:
- Keep everything $0 (local Ollama + free LLM ladder via LiteLLM, local Docker Compose / kind / free tiers).
- Never route sensitive data to non-local models (`enforce_data_classification` in `agent_platform.gateway`).
- NEVER modify `checks/`, `.github/`, or `Makefile` — checkers are read-only so the agent cannot grade itself.
- Follow Python 3.12 + `uv` conventions; add any new packages via `uv add`.
- After implementing, run `make check-p{phase}` and fix any failures until it exits 0.
- Do NOT skip tests or mock away the core requirement.

--- SPECIFICATION (`specs/phase-{phase:02d}.md`) ---
{spec_text}
"""
    print(prompt)
    return 0


if __name__ == "__main__":
    sys.exit(main())
