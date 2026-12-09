"""Phase 0 offline smoke test.

Verifies:
1. Ollama is reachable locally
2. LiteLLM proxy is reachable and routes `local/chat` + `local/embed`
3. Postgres + pgvector stores and queries an embedding
4. Redis responds to PING
5. Phoenix UI / OTLP endpoint is reachable and receives a trace
6. Privacy routing guardrail blocks sending sensitive data to non-local models
7. Starter MCP server registers expected tools
"""

from __future__ import annotations

import sys

import httpx
import psycopg
import redis
from pgvector.psycopg import register_vector
from rich.console import Console

from agent_platform.config import settings
from agent_platform.gateway import (
    PrivacyRoutingError,
    chat_completion,
    create_embedding,
    enforce_data_classification,
)
from agent_platform.mcp_server import mcp
from agent_platform.telemetry import flush_traces, get_tracer

console = Console()


def main() -> int:
    tracer = get_tracer("agent-platform-smoke")
    with tracer.start_as_current_span("phase0.smoke") as span:
        # 1. Privacy guardrail
        try:
            enforce_data_classification("free/smart", sensitive=True)
            console.print("[red]FAIL[/red] Privacy guardrail did not block free/smart!")
            return 1
        except PrivacyRoutingError:
            console.print("[green]PASS[/green] Privacy guardrail blocks sensitive -> cloud routing")

        # 2. Ollama
        r = httpx.get(f"{settings.ollama_host_base}/api/version", timeout=5.0)
        r.raise_for_status()
        console.print(f"[green]PASS[/green] Ollama reachable: {r.json()}")

        # 3. Redis
        rc = redis.from_url(settings.redis_url)
        assert rc.ping() is True
        console.print("[green]PASS[/green] Redis PING ok")

        # 4. Phoenix
        pr = httpx.get(f"{settings.phoenix_url}/", timeout=5.0)
        pr.raise_for_status()
        console.print(f"[green]PASS[/green] Phoenix reachable at {settings.phoenix_url}")

        # 5. LiteLLM -> local/chat
        reply = chat_completion(
            "Reply with the single word OK.",
            model="local/chat",
            sensitive=True,
            max_tokens=256,
        )
        assert reply.strip(), "Empty reply from local/chat"
        console.print(f"[green]PASS[/green] LiteLLM local/chat replied: {reply.strip()[:80]!r}")

        # 6. LiteLLM -> local/embed -> Postgres pgvector
        vec = create_embedding("Phase 0 offline smoke test embedding", model="local/embed")
        assert len(vec) == 768, f"Expected 768-dim embedding, got {len(vec)}"
        with psycopg.connect(settings.database_url) as conn:
            register_vector(conn)
            with conn.cursor() as cur:
                cur.execute(
                    "INSERT INTO smoke_embeddings (content, embedding) VALUES (%s, %s)",
                    ("phase0-smoke", vec),
                )
                cur.execute(
                    "SELECT content, embedding <=> %s::vector AS dist "
                    "FROM smoke_embeddings ORDER BY dist ASC LIMIT 1",
                    (vec,),
                )
                row = cur.fetchone()
                assert row is not None and row[0] == "phase0-smoke"
            conn.commit()
        console.print(f"[green]PASS[/green] pgvector insert + similarity query ok (dim={len(vec)})")

        # 7. Starter MCP server tools
        tool_names = set(mcp._tool_manager._tools.keys())
        expected = {"list_phases", "get_phase_spec", "run_phase_check", "platform_health", "local_chat"}
        assert expected.issubset(tool_names), f"Missing MCP tools: {expected - tool_names}"
        console.print(f"[green]PASS[/green] Starter MCP server exposes {len(tool_names)} tools")

        span.set_attribute("smoke.status", "ok")

    flush_traces()
    console.print("[bold green]ALL PHASE 0 SMOKE CHECKS PASSED.[/bold green]")
    return 0


if __name__ == "__main__":
    sys.exit(main())
