"""Automated phase checker runner for Phases 0..15 (and `all`).

Usage:
    uv run python checks/run_check.py 0
    uv run python checks/run_check.py all
"""

from __future__ import annotations

import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path

from rich.console import Console
from rich.table import Table

REPO_ROOT = Path(__file__).resolve().parents[1]
console = Console()


@dataclass
class PhaseCheck:
    num: int
    name: str
    required_paths: list[str] = field(default_factory=list)
    test_command: list[str] | None = None
    custom_command: list[str] | None = None


PHASE_CHECKS: dict[int, PhaseCheck] = {
    0: PhaseCheck(
        num=0,
        name="Zero-cost local platform bootstrap + starter MCP",
        required_paths=[
            "compose.yaml",
            "litellm.config.yaml",
            "Makefile",
            "src/agent_platform/gateway.py",
            "src/agent_platform/mcp_server.py",
            "scripts/smoke.py",
            "specs/phase-00.md",
        ],
        test_command=[sys.executable, "-m", "pytest", "tests/test_phase0.py", "-q"],
        custom_command=[sys.executable, "scripts/smoke.py"],
    ),
    1: PhaseCheck(
        num=1,
        name="Fundamentals from scratch (loop, tools, budgets, prefix stability)",
        required_paths=[
            "src/agent_platform/raw_agent.py",
            "tests/test_phase1.py",
        ],
        test_command=[sys.executable, "-m", "pytest", "tests/test_phase1.py", "-q"],
    ),
    2: PhaseCheck(
        num=2,
        name="Core frameworks & observability (LangChain, LangGraph, Pydantic AI)",
        required_paths=[
            "sprints/langchain",
            "sprints/langgraph",
            "sprints/pydantic_ai",
            "docs/framework-scoreboard.md",
            "tests/test_phase2.py",
        ],
        test_command=[sys.executable, "-m", "pytest", "tests/test_phase2.py", "-q"],
    ),
    3: PhaseCheck(
        num=3,
        name="Smart RAG & vectorization (Product A + LlamaIndex + Haystack)",
        required_paths=[
            "products/knowledge",
            "sprints/llamaindex",
            "sprints/haystack",
            "evals/rag_golden.json",
            "tests/test_phase3.py",
        ],
        test_command=[sys.executable, "-m", "pytest", "tests/test_phase3.py", "-q"],
    ),
    4: PhaseCheck(
        num=4,
        name="Protocols & agent UIs (MCP OAuth, A2A, AG-UI, Skills)",
        required_paths=[
            "products/knowledge/mcp_server.py",
            "products/knowledge/agent_card.json",
            "tests/test_phase4.py",
        ],
        test_command=[sys.executable, "-m", "pytest", "tests/test_phase4.py", "-q"],
    ),
    5: PhaseCheck(
        num=5,
        name="Memory & context engineering (LangMem, Letta, Mem0, Zep)",
        required_paths=[
            "sprints/memory",
            "docs/memory-scoreboard.md",
            "tests/test_phase5.py",
        ],
        test_command=[sys.executable, "-m", "pytest", "tests/test_phase5.py", "-q"],
    ),
    6: PhaseCheck(
        num=6,
        name="Production backend (Keycloak auth, RLS, backpressure, k6 load)",
        required_paths=[
            "src/agent_platform/auth.py",
            "src/agent_platform/backpressure.py",
            "tests/test_phase6_tenancy.py",
        ],
        test_command=[sys.executable, "-m", "pytest", "tests/test_phase6_tenancy.py", "-q"],
    ),
    7: PhaseCheck(
        num=7,
        name="Durable execution (Temporal, kill-test, LangGraph Platform)",
        required_paths=[
            "src/agent_platform/workflows",
            "docs/durability-comparison.md",
            "tests/test_phase7_durable.py",
        ],
        test_command=[sys.executable, "-m", "pytest", "tests/test_phase7_durable.py", "-q"],
    ),
    8: PhaseCheck(
        num=8,
        name="Vendor agent SDKs (OpenAI, ADK, Claude, MS, Strands, smolagents, Mastra)",
        required_paths=[
            "sprints/openai_agents",
            "sprints/google_adk",
            "sprints/strands",
            "sprints/smolagents",
            "docs/framework-scoreboard.md",
            "tests/test_phase8.py",
        ],
        test_command=[sys.executable, "-m", "pytest", "tests/test_phase8.py", "-q"],
    ),
    9: PhaseCheck(
        num=9,
        name="Multi-agent, swarms & Software Factory (Product B)",
        required_paths=[
            "products/factory",
            "sprints/crewai",
            "docs/factory-benchmark.md",
            "tests/test_phase9_factory.py",
        ],
        test_command=[sys.executable, "-m", "pytest", "tests/test_phase9_factory.py", "-q"],
    ),
    10: PhaseCheck(
        num=10,
        name="Browser, computer-use & voice agents",
        required_paths=[
            "sprints/browser_agent",
            "sprints/voice_agent",
            "tests/test_phase10.py",
        ],
        test_command=[sys.executable, "-m", "pytest", "tests/test_phase10.py", "-q"],
    ),
    11: PhaseCheck(
        num=11,
        name="Security, privacy & guardrails (THREAT_MODEL, Presidio, injection)",
        required_paths=[
            "docs/THREAT_MODEL.md",
            "src/agent_platform/privacy.py",
            "tests/test_phase11_security.py",
            "tests/test_phase11_privacy.py",
        ],
        test_command=[
            sys.executable,
            "-m",
            "pytest",
            "tests/test_phase11_security.py",
            "tests/test_phase11_privacy.py",
            "-q",
        ],
    ),
    12: PhaseCheck(
        num=12,
        name="Evals, LLMOps & DSPy (CI eval gate)",
        required_paths=[
            "evals/run_ci_eval.py",
            ".github/workflows/eval-gate.yml",
            "sprints/dspy",
            "tests/test_phase12.py",
        ],
        test_command=[sys.executable, "-m", "pytest", "tests/test_phase12.py", "-q"],
    ),
    13: PhaseCheck(
        num=13,
        name="Model serving & fine-tuning (MLX/llama.cpp, vLLM, Unsloth LoRA)",
        required_paths=[
            "docs/serving-finetune-report.md",
            "tests/test_phase13.py",
        ],
        test_command=[sys.executable, "-m", "pytest", "tests/test_phase13.py", "-q"],
    ),
    14: PhaseCheck(
        num=14,
        name="Deploy to production for free (Helm, k3s, Terraform, canary)",
        required_paths=[
            "deploy/helm",
            "deploy/terraform",
            "docs/runbooks",
            "tests/test_phase14.py",
        ],
        test_command=[sys.executable, "-m", "pytest", "tests/test_phase14.py", "-q"],
    ),
    15: PhaseCheck(
        num=15,
        name="FDE capstone simulation (Acme Insurance case study)",
        required_paths=[
            "docs/fde-case-study/solution-brief.md",
            "docs/fde-case-study/eval-report.md",
            "tests/test_phase15.py",
        ],
        test_command=[sys.executable, "-m", "pytest", "tests/test_phase15.py", "-q"],
    ),
}


def run_one(phase: int, verbose: bool = True) -> tuple[bool, str]:
    check = PHASE_CHECKS[phase]
    missing = [p for p in check.required_paths if not (REPO_ROOT / p).exists()]
    if missing:
        msg = f"Missing {len(missing)} required artifact(s): {', '.join(missing[:4])}"
        if verbose:
            console.print(f"[bold red]FAIL[/bold red] Phase {phase} ({check.name})")
            for m in missing:
                console.print(f"  - missing: [yellow]{m}[/yellow]")
            console.print(
                f"  [dim]Tip: run `make prompt-p{phase}` and paste into your coding agent to generate Phase {phase}.[/dim]"
            )
        return False, msg

    for label, cmd in [("unit/integration tests", check.test_command), ("live check", check.custom_command)]:
        if not cmd:
            continue
        proc = subprocess.run(cmd, cwd=REPO_ROOT, capture_output=not verbose, text=True, check=False)
        if proc.returncode != 0:
            msg = f"{label} failed (exit {proc.returncode})"
            if verbose:
                console.print(f"[bold red]FAIL[/bold red] Phase {phase}: {msg}")
            return False, msg

    if verbose:
        console.print(f"[bold green]PASS[/bold green] Phase {phase} ({check.name})")
    return True, "All required artifacts & tests passed"


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: python checks/run_check.py <0..15|all>", file=sys.stderr)
        return 1

    arg = sys.argv[1]
    if arg == "all":
        table = Table(title="Agent Platform — Phase Checker Summary (v3)")
        table.add_column("Phase", justify="right")
        table.add_column("Name")
        table.add_column("Status")
        table.add_column("Detail")
        passed = 0
        for num in sorted(PHASE_CHECKS):
            ok, detail = run_one(num, verbose=False)
            if ok:
                passed += 1
            status = "[green]PASS[/green]" if ok else "[yellow]PENDING[/yellow]"
            table.add_row(str(num), PHASE_CHECKS[num].name, status, detail)
        console.print(table)
        console.print(f"Passed {passed}/{len(PHASE_CHECKS)} phases.")
        return 0

    if not arg.isdigit() or int(arg) not in PHASE_CHECKS:
        print(f"Unknown phase: {arg}. Expected 0..15 or all.", file=sys.stderr)
        return 1

    ok, _ = run_one(int(arg), verbose=True)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
