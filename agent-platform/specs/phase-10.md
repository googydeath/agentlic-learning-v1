# Phase 10: Browser, Computer-Use & Voice Agents
## Goal
Build a sandboxed browser agent (Playwright MCP / Browser Use / Stagehand) completing a 5-step local web form with untrusted-page injection defenses, and a $0 local voice agent (Pipecat or LiveKit Agents + Whisper + local LLM + local TTS with barge-in) fronting Product A.

## Required Artifacts (checked by `make check-p10`)
- `sprints/browser_agent/` (demo app + browser agent + reliability benchmark)
- `sprints/voice_agent/` (local STT -> LLM -> TTS pipeline + latency metrics)
- `tests/test_phase10.py`

## Verification
- `make check-p10` (or `make test-p10`) exits 0.
