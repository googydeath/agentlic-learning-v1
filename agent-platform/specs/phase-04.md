# Phase 4: Protocols & Agent UIs (MCP OAuth, A2A, AG-UI, Agent Skills)
## Goal
Upgrade the starter MCP server into an authenticated Knowledge Agent MCP server (streamable HTTP + Keycloak OAuth 2.1 + per-user tool scopes + tool-descriptor hash pinning), publish an A2A Agent Card with cross-agent delegation, package 2 Agent Skills, and wire an AG-UI / Vercel AI SDK streaming frontend with human-approval buttons.

## Required Artifacts (checked by `make check-p4`)
- `products/knowledge/mcp_server.py` (OAuth-protected MCP server + hash-pinning client)
- `products/knowledge/agent_card.json` (A2A Agent Card + delegating caller)
- `tests/test_phase4.py` (verifies unauthenticated MCP rejection, scoped tool visibility, and hash-mismatch re-approval trigger)

## Verification
- `make up PROFILE=auth` (if needed) and `make check-p4` (or `make test-p4`) exits 0.
