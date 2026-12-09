# Phase 0: Zero-Cost Local Platform Bootstrap + Starter MCP
## Goal
Stand up the 100% local, zero-cost foundation (`core` profile) with Ollama, LiteLLM, Postgres+pgvector, Redis, Arize Phoenix, OTel tracing, privacy routing guardrails, and the starter MCP server.

## Required Artifacts (checked by `make check-p0`)
- `compose.yaml`, `litellm.config.yaml`, `Makefile`
- `src/agent_platform/gateway.py` (with `enforce_data_classification` blocking `sensitive=True` -> non-`local/*`)
- `src/agent_platform/mcp_server.py` (FastMCP server with `list_phases`, `get_phase_spec`, `run_phase_check`, `platform_health`, `local_chat`)
- `scripts/smoke.py` and `tests/test_phase0.py`

## Verification
1. `make setup && make up`
2. `make check-p0` (runs `pytest tests/test_phase0.py` and `scripts/smoke.py`)
3. Optional: `make smoke-free` after adding free cloud keys to `.env`
4. Optional: `make mcp` to start the MCP server over stdio.
