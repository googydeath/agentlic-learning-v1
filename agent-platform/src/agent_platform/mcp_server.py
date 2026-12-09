"""Starter MCP server for the Agent Platform (stdio transport).

Exposes phase specs, automated phase checkers, platform health, and local LLM chat
over Model Context Protocol (MCP). Extended in Phase 4 with RAG search + Keycloak OAuth.
"""

from __future__ import annotations

import json
import subprocess
import sys

import httpx
from mcp.server.mcpserver import MCPServer

from agent_platform.config import REPO_ROOT, settings
from agent_platform.gateway import chat_completion

mcp = MCPServer("agent-platform")


@mcp.tool()
def list_phases() -> str:
    """List all 16 phases (0..15) and their code-generation spec files."""
    specs_dir = REPO_ROOT / "specs"
    items = []
    for path in sorted(specs_dir.glob("phase-*.md")):
        first_line = path.read_text(encoding="utf-8").splitlines()[0].lstrip("# ").strip()
        items.append({"file": str(path.relative_to(REPO_ROOT)), "title": first_line})
    return json.dumps(items, indent=2)


@mcp.tool()
def get_phase_spec(phase: int) -> str:
    """Return the full code-generation specification for a phase (0..15)."""
    spec_path = REPO_ROOT / "specs" / f"phase-{phase:02d}.md"
    if not spec_path.exists():
        return f"Spec not found for phase {phase} (expected {spec_path.name})."
    return spec_path.read_text(encoding="utf-8")


@mcp.tool()
def run_phase_check(phase: int) -> str:
    """Run the automated checker for a phase (0..15) and return its output."""
    proc = subprocess.run(
        [sys.executable, str(REPO_ROOT / "checks" / "run_check.py"), str(phase)],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    return json.dumps(
        {
            "phase": phase,
            "exit_code": proc.returncode,
            "stdout": proc.stdout,
            "stderr": proc.stderr,
        },
        indent=2,
    )


@mcp.tool()
def platform_health() -> str:
    """Check health of local services: Ollama, LiteLLM, Phoenix."""
    checks: dict[str, str] = {}
    targets = {
        "ollama": f"{settings.ollama_host_base}/api/version",
        "litellm": settings.litellm_base_url.removesuffix("/v1") + "/health/liveliness",
        "phoenix": f"{settings.phoenix_url}/",
    }
    for name, url in targets.items():
        try:
            r = httpx.get(url, timeout=3.0)
            checks[name] = f"ok ({r.status_code})"
        except httpx.HTTPError as exc:
            checks[name] = f"down ({exc.__class__.__name__})"
    return json.dumps(checks, indent=2)


@mcp.tool()
def local_chat(prompt: str) -> str:
    """Send a prompt to the local Ollama model via LiteLLM (100% private, $0)."""
    return chat_completion(prompt=prompt, model="local/chat", sensitive=True)


@mcp.resource("spec://phase/{phase}")
def phase_spec_resource(phase: int) -> str:
    """Read a phase spec as an MCP resource."""
    return get_phase_spec(phase)


def main() -> None:
    mcp.run()


if __name__ == "__main__":
    main()
