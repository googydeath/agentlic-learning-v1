# Phase 11: Security, Privacy & Guardrails (THREAT_MODEL, Presidio, Red-Teaming)
## Goal
Build architectural defenses against prompt injection (dual-LLM / plan-then-execute, egress allow-lists, no secrets in sandboxes), run promptfoo red-team & garak scans, integrate Presidio PII redaction/pseudonymization + right-to-delete across all stores, and benchmark NeMo Guardrails vs Guardrails AI vs local Llama Guard.

## Required Artifacts (checked by `make check-p11`)
- `docs/THREAT_MODEL.md` (lethal trifecta + STRIDE for Product A & B)
- `src/agent_platform/privacy.py` (Presidio redaction, reversible pseudonymization, `local_only` guard, right-to-delete, audit log)
- `tests/test_phase11_security.py` (injection suite blocked by architecture)
- `tests/test_phase11_privacy.py` (seeded PII never leaks to cloud/logs/traces; delete removes it everywhere)

## Verification
- `make up PROFILE=privacy` and `make check-p11` (`make test-security` / `make test-privacy`) exits 0.
