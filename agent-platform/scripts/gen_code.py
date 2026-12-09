"""Automated code generator for any phase (0..15) using the LiteLLM gateway.

Usage:
    uv run python scripts/gen_code.py 1               # generate Phase 1 using free/smart (fallback local/chat)
    uv run python scripts/gen_code.py 1 --model local/chat
    uv run python scripts/gen_code.py 1 --dry-run
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

from rich.console import Console

from agent_platform.config import REPO_ROOT
from agent_platform.gateway import chat_completion

console = Console()

SYSTEM_INSTRUCTIONS = """You are a senior AI Systems Engineer generating production Python 3.12 code.
Return ONLY a valid JSON object matching this exact schema (no markdown fences, no prose):
{
  "files": [
    {
      "path": "relative/path/inside/agent-platform.py",
      "content": "full file contents"
    }
  ]
}
Rules:
- Paths MUST be relative to the repo root and must NOT contain '..' or leading '/'.
- Generate complete, runnable code and pytest tests that satisfy every Required Artifact in the spec.
- Use `agent_platform.gateway` for LLM calls and respect `enforce_data_classification`.
"""


def parse_json_payload(raw: str) -> dict:
    text = raw.strip()
    if text.startswith("```"):
        lines = text.splitlines()
        if lines and lines[0].startswith("```"):
            lines = lines[1:]
        if lines and lines[-1].strip() == "```":
            lines = lines[:-1]
        text = "\n".join(lines).strip()
    return json.loads(text)


PROTECTED_PREFIXES = ("checks/", ".github/", "Makefile")


def safe_write(rel_path: str, content: str, dry_run: bool) -> Path:
    normalized = rel_path.removeprefix("./")
    if normalized.startswith(PROTECTED_PREFIXES) or normalized == "checks":
        raise ValueError(
            f"Refusing to modify protected grader/CI path: {rel_path}. "
            "Generated code cannot edit its own checks."
        )
    candidate = (REPO_ROOT / rel_path).resolve()
    if not str(candidate).startswith(str(REPO_ROOT.resolve())):
        raise ValueError(f"Refusing to write outside repo root: {rel_path}")
    if dry_run:
        console.print(f"[cyan][dry-run][/cyan] would write {rel_path} ({len(content)} bytes)")
    else:
        candidate.parent.mkdir(parents=True, exist_ok=True)
        candidate.write_text(content, encoding="utf-8")
        console.print(f"[green]WROTE[/green] {rel_path} ({len(content)} bytes)")
    return candidate


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate phase code from specs/phase-NN.md via LiteLLM")
    parser.add_argument("phase", type=int, help="Phase number (0..15)")
    parser.add_argument("--model", default="local/chat", help="LiteLLM model alias (default: local/chat)")
    parser.add_argument("--dry-run", action="store_true", help="Print files without writing")
    parser.add_argument("--no-check", action="store_true", help="Skip running make check-pN after generation")
    args = parser.parse_args()

    spec_path = REPO_ROOT / "specs" / f"phase-{args.phase:02d}.md"
    if not spec_path.exists():
        console.print(f"[red]Spec not found:[/red] {spec_path}")
        return 1

    spec = spec_path.read_text(encoding="utf-8")
    sensitive = args.model.startswith("local/")
    prompt = f"{SYSTEM_INSTRUCTIONS}\n\n--- SPECIFICATION ---\n{spec}"

    console.print(f"Generating Phase {args.phase} via [bold]{args.model}[/bold]...")
    raw = chat_completion(prompt=prompt, model=args.model, sensitive=sensitive, max_tokens=4096)

    try:
        data = parse_json_payload(raw)
        files = data.get("files", [])
        if not isinstance(files, list) or not files:
            raise ValueError("JSON response contained no 'files' entries")
    except (json.JSONDecodeError, ValueError, KeyError) as exc:
        console.print(f"[red]Failed to parse model JSON output:[/red] {exc}")
        console.print("[dim]Tip: try `--model free/smart` or ask your coding agent with `make prompt-pN`.[/dim]")
        return 1

    for entry in files:
        safe_write(entry["path"], entry["content"], dry_run=args.dry_run)

    if not args.dry_run and not args.no_check:
        console.print(f"\nRunning checker for Phase {args.phase}...")
        proc = subprocess.run(
            [sys.executable, str(REPO_ROOT / "checks" / "run_check.py"), str(args.phase)],
            cwd=REPO_ROOT,
            check=False,
        )
        return proc.returncode
    return 0


if __name__ == "__main__":
    sys.exit(main())
