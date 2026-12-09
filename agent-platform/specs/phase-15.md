# Phase 15: FDE Capstone Simulation (Acme Insurance Case Study)
## Goal
Execute a full end-to-end Forward Deployed Engineer simulation for fictional customer Acme Insurance (synthetic data only): discovery & solution brief, 2 customer MCP integrations + second Keycloak IdP realm, config-only customer-VPC k3s deployment with `local_only` residency & shadow mode, business eval readout, exec deck, and 5 system-design interview drills.

## Required Artifacts (checked by `make check-p15`)
- `docs/fde-case-study/solution-brief.md`
- `docs/fde-case-study/eval-report.md`
- `tests/test_phase15.py` (verifies config-only tenant deployment + customer MCP integration)

## Verification
- `make check-p15` (or `make test-p15`) exits 0.
