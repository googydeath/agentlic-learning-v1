# Phase 2: Core Frameworks & Observability (LangChain v1, LangGraph, Pydantic AI)
## Goal
Complete Tier-S mastery sprints for LangChain v1, LangGraph, and Pydantic AI on the shared **support-ticket triage agent** (KB search tool -> classify -> draft reply -> human approval), plus observability comparison across Phoenix, Langfuse (self-hosted), and LangSmith (free dev tier).

## Required Artifacts (checked by `make check-p2`)
- `sprints/langchain/` (using `create_agent` + custom middleware for PII/limits/fallback)
- `sprints/langgraph/` (StateGraph, reducers, subgraphs, `interrupt()` HITL, PostgresSaver checkpointer, time travel)
- `sprints/pydantic_ai/` (typed deps, output validators, tool retries, OTel tracing)
- `docs/framework-scoreboard.md` (populated with rows for LangChain, LangGraph, Pydantic AI)
- `docs/internals/langchain.md`, `docs/internals/langgraph.md`, `docs/internals/pydantic_ai.md`
- `tests/test_phase2.py` running the shared 20-case triage set against all 3 implementations

## Verification
- `make check-p2` (or `make test-p2`) exits 0 and prints the scoreboard.
