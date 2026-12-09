# Phase 5: Memory & Context Engineering (LangMem, Letta, Mem0, Zep/Graphiti)
## Goal
Implement short-term and long-term memory (semantic/episodic/procedural) across LangMem, Letta, Mem0, and Zep/Graphiti using local models, evaluate on 15 multi-session scenarios, and expose per-user memory deletion for Phase 11 privacy.

## Required Artifacts (checked by `make check-p5`)
- `sprints/memory/` (implementations + shared 15-scenario multi-session harness)
- `docs/memory-scoreboard.md` (recall, staleness, wrong-memory rate, and chosen Product A memory layer)
- `tests/test_phase5.py` (multi-session recall + per-user delete test)

## Verification
- `make check-p5` (or `make test-p5`) exits 0.
