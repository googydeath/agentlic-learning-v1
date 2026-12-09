# Phase 1: Fundamentals from Scratch (Loop, Tools, Budgets, Prefix Stability)
## Goal
**Hand-write the core agent loop yourself** (do not auto-generate `raw_agent.py` — this is the foundation you must internalize before delegating later phases to agents). Build a framework-free agent harness directly on the OpenAI-compatible LiteLLM client (`local/chat` and `free/smart`), with structured outputs (Pydantic + Instructor/Outlines), parallel tool calls, hard step/token/virtual-dollar budgets, cache-prefix-stable context compaction, and an **early prompt-injection defense test** (untrusted tool output cannot hijack control flow).

## Required Artifacts (checked by `make check-p1`)
- `src/agent_platform/raw_agent.py` (hand-written):
  - Tool registry with JSON-schema generation & error-as-observation
  - Structured output helper with validation retry (plus Instructor / Outlines comparison)
  - Agent loop enforcing `max_steps`, `max_tokens`, and `max_virtual_usd`
  - Context compaction that preserves byte-identical static system prompt + tool definitions prefix
- `tests/test_phase1.py`:
  - 10 scripted tool tasks (calculator, mock file search, mock HTTP fetch)
  - Runaway-loop test killed by budget cap
  - Compaction prefix-stability assertion
  - Early prompt-injection test (poisoned tool output does not trigger disallowed tool call)

## Calibration & Verification
1. Time yourself on Phases 0 and 1, then re-estimate the ~420h plan baseline using your actual pace.
2. `make check-p1` (or `make test-p1`) exits 0.
