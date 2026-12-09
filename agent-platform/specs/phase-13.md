# Phase 13: Model Serving & Fine-Tuning on Free GPUs (MLX, vLLM, Unsloth LoRA)
## Goal
Benchmark Ollama vs llama.cpp vs MLX on Apple Silicon, serve an open model with vLLM on a free Colab/Kaggle GPU behind LiteLLM, and LoRA fine-tune a small model with Unsloth on the triage format (export to GGUF -> Ollama -> compare prompted vs DSPy vs LoRA).

## Required Artifacts (checked by `make check-p13`)
- `docs/serving-finetune-report.md` (tokens/sec, memory, and prompted vs DSPy vs LoRA eval table)
- `tests/test_phase13.py` (validates report metrics + local model invocation)

## Verification
- `make check-p13` (or `make test-p13`) exits 0.
