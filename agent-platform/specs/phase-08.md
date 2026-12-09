# Phase 8: Vendor Agent SDKs (OpenAI, Google ADK, Claude, MS, Strands, smolagents, Mastra)
## Goal
Complete Tier-A mastery sprints for OpenAI Agents SDK, Google ADK, Claude Agent SDK (via LiteLLM route), Microsoft Agent Framework, Strands Agents, smolagents, and Mastra (TypeScript) on the shared triage task, running on the $0 free ladder.

## Required Artifacts (checked by `make check-p8`)
- `sprints/openai_agents/`, `sprints/google_adk/`, `sprints/strands/`, `sprints/smolagents/` (plus Claude, MS, Mastra)
- `docs/framework-scoreboard.md` updated with >=14 frameworks
- `tests/test_phase8.py` validating all sprint runners against the shared triage test cases

## Verification
- `make check-p8` (or `make test-p8`) exits 0.
