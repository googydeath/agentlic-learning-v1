# Phase 6: Production Backend (Keycloak Auth, RLS, Backpressure, LiteLLM Gateway)
## Goal
Harden the platform with Keycloak OIDC JWT validation, RBAC, Postgres Row-Level Security (`tenant_id`), on-behalf-of downscoped agent tokens, Redis per-tenant rate limits, bounded queues with 429/503 + `Retry-After` load shedding, circuit breakers, semantic cache, transactional outbox, and k6/Locust load testing.

## Required Artifacts (checked by `make check-p6`)
- `src/agent_platform/auth.py` (JWT/JWKS verification, RBAC, OBO token scoping)
- `src/agent_platform/backpressure.py` (bounded queue, load shedding, circuit breaker, SSE disconnect cancel)
- `tests/test_phase6_tenancy.py` (proves Postgres RLS blocks a deliberately buggy cross-tenant query + load-shedding behavior)

## Verification
- `make check-p6` (or `make load` / `make test-tenancy`) exits 0.
