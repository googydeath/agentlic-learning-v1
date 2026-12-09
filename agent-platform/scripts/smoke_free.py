"""Probe configured free cloud LLM tiers through LiteLLM (synthetic data only)."""

from __future__ import annotations

import sys

from rich.console import Console
from rich.table import Table

from agent_platform.config import settings
from agent_platform.gateway import chat_completion

console = Console()

PROVIDERS = [
    ("free/gemini", "GEMINI_API_KEY", settings.gemini_api_key),
    ("free/groq", "GROQ_API_KEY", settings.groq_api_key),
    ("free/openrouter", "OPENROUTER_API_KEY", settings.openrouter_api_key),
    ("free/mistral", "MISTRAL_API_KEY", settings.mistral_api_key),
]


def main() -> int:
    table = Table(title="Free Cloud LLM Ladder Probe (Synthetic Data Only)")
    table.add_column("Alias")
    table.add_column("Env Var")
    table.add_column("Status")
    table.add_column("Detail")

    for alias, env_var, key in PROVIDERS:
        if not key:
            table.add_row(alias, env_var, "[yellow]SKIPPED[/yellow]", "Key not set in .env")
            continue
        try:
            out = chat_completion(
                "Reply with the single word PONG.",
                model=alias,
                sensitive=False,
                max_tokens=16,
            )
            table.add_row(alias, env_var, "[green]OK[/green]", out.strip()[:60])
        except Exception as exc:  # noqa: BLE001
            table.add_row(alias, env_var, "[red]ERROR[/red]", str(exc)[:80])

    console.print(table)
    return 0


if __name__ == "__main__":
    sys.exit(main())
