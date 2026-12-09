# Phase 7: Durable Execution (Temporal, Kill-Test, LangGraph Platform, Restate/DBOS/Inngest)
## Goal
Wrap long-running ingestion and Software Factory jobs in Postgres-backed Temporal workflows with idempotent side-effecting activities, human-approval signals, workflow versioning, and randomized SIGKILL chaos tests. Compare against LangGraph Platform and Restate/DBOS/Inngest.

## Required Artifacts (checked by `make check-p7`)
- `src/agent_platform/workflows/` (Temporal workflows, idempotent activities, Pydantic AI Temporal integration)
- `docs/durability-comparison.md` (Temporal vs LangGraph checkpointer vs Restate/DBOS/Inngest)
- `tests/test_phase7_durable.py` (kill-at-every-step / restart-survival assertions with zero duplicate side effects)

## Verification
- `make up PROFILE=durable` and `make check-p7` (or `make chaos-durable`) exits 0.
