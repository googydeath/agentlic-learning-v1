# Phase 1: Fundamentals from Scratch (Loop, Tools, Budgets, Prefix Stability)
## Goal
Build a framework-free agent loop directly on the OpenAI-compatible LiteLLM client (`local/chat` and `free/smart`), with structured outputs (Pydantic + Instructor/Outlines), parallel tool calls, hard step/token/virtual-dollar budgets, and cache-prefix-stable context compaction.

## Required Artifacts (checked by `make check-p1`)
- `src/agent_platform/raw_agent.py`:
  - Tool registry with JSON-schema generation & error-as-observation
  - Structured output helper with validation retry (plus Instructor / Outlines comparison)
  - Agent loop enforcing `max_steps`, `max_tokens`, and `max_virtual_usd`
  - Context compaction that preserves byte-identical static system prompt + tool definitions prefix
- `tests/test_phase1.py`:
  - 10 scripted tool tasks (calculator, mock file search, mock HTTP fetch)
  - Runaway-loop test killed by budget cap
  - Compaction prefix-stability assertion

## Verification
- `make check-p1` (or `make test-p1`) exits 0.
