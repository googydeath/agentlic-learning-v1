# Phase 14: Deploy to Production for Free (Helm, k3s, Oracle Free, Terraform, Canary)
## Goal
Build multi-arch ARM64 non-root containers with Trivy + SBOM, deploy via Helm to local kind/k3d and an Oracle Always Free k3s VM provisioned with OpenTofu/Terraform (plus Neon/Supabase free Postgres, Upstash free Redis, Cloudflare Tunnel HTTPS, KEDA autoscaling, Cloud Run comparison, GitHub Actions canary + rollback, SLOs & 3 runbooks).

## Required Artifacts (checked by `make check-p14`)
- `deploy/helm/` (valid Helm chart, passes `helm lint`)
- `deploy/terraform/` (OpenTofu/Terraform configs, passes validate)
- `docs/runbooks/` (3 runbooks: free-quota exhaustion, provider outage, injection incident)
- `tests/test_phase14.py`

## Verification
- `make check-p14` (or `make deploy-local`) exits 0.
