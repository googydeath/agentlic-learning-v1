# Phase 12: Evals, LLMOps & Prompt Optimization (DSPy + CI Eval Gate)
## Goal
Conduct trace error analysis (50+ traces -> failure taxonomy), compare Ragas, DeepEval, promptfoo, and Inspect AI, calibrate binary LLM-as-judge prompts, compute pass@k and pass^k, wire a free GitHub Actions CI eval gate that blocks regressions, and run a DSPy optimization sprint on triage.

## Required Artifacts (checked by `make check-p12`)
- `evals/run_ci_eval.py` (fast PR eval gate exiting non-zero on regression)
- `.github/workflows/eval-gate.yml`
- `sprints/dspy/` (before/after prompt optimization benchmark)
- `tests/test_phase12.py`

## Verification
- `make check-p12` (or `make eval-ci`) exits 0.
