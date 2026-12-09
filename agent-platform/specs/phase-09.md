# Phase 9: Multi-Agent, Swarms & Software Factory (Product B)
## Goal
Benchmark multi-agent patterns (supervisor, swarm/handoffs, CrewAI, critic/debate, map-reduce), then build Product B: a Temporal-backed Software Factory (spec-kit spec -> human approval -> planner DAG -> 2-3 parallel coder agents in isolated git worktrees + Docker sandboxes -> verification gate -> read-only reviewer -> human approval -> idempotent PR). Compare custom harness vs OpenHands vs mini-swe-agent/Aider.

## Required Artifacts (checked by `make check-p9`)
- `products/factory/` (orchestrator, sandbox runner, verification gate, merge coordinator)
- `sprints/crewai/` (crews + flows sprint)
- `docs/factory-benchmark.md` (15-issue toy repo benchmark: pass rate, virtual $/issue, wall-clock time)
- `tests/test_phase9_factory.py`

## Verification
- `make check-p9` (or `make factory ISSUE=1`) exits 0.
