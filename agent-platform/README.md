# Agent Platform (v3 — Zero-Cost, Agent-Driven)

This is the executable workspace for [agentic-ai-engineering-plan-v3.md](../agentic-ai-engineering-plan-v3.md).
You **do not** have to hand-write the code — every phase has a machine-readable spec (`specs/phase-NN.md`), a prompt generator (`make prompt-pN`), a starter MCP server (`make mcp`), and an automated checker (`make check-pN`).

## Quickstart (Phase 0 — works 100% offline, $0)
```bash
make setup        # creates .env and installs Python 3.12 env via uv
make up           # starts Postgres+pgvector, Redis, LiteLLM, Phoenix
make check-p0     # runs unit tests + live offline smoke test
make mcp          # runs the starter MCP server (stdio)
```

## Agent-Driven Workflow (Phases 1–15)
1. **Generate code with your agent:** run `make prompt-p1` and paste it into your coding agent (or connect your agent to this repo's MCP server via `make mcp` and ask it to call `get_phase_spec(1)`).
2. **Verify automatically:** run `make check-p1` (or `make check-all` for the full 16-phase dashboard).
3. **Own the understanding:** review the generated diff, intentionally break it (3 failure modes), and record your 5-minute teach-back.

## Starter MCP Server
`src/agent_platform/mcp_server.py` exposes these MCP tools out of the box (and Phase 4 extends it with RAG search + Keycloak OAuth):
- `list_phases` — list all 16 phase specs
- `get_phase_spec(phase)` — read `specs/phase-NN.md`
- `run_phase_check(phase)` — execute `checks/run_check.py` and return pass/fail JSON
- `platform_health` — check Ollama, LiteLLM, and Phoenix
- `local_chat(prompt)` — private, offline local LLM call via LiteLLM
