# Phase 3: Smart RAG & Vectorization (Product A + LlamaIndex + Haystack)
## Goal
Build Product A (Enterprise Knowledge Agent) over a public mixed-format corpus (PDF/HTML/MD/CSV) with `tenant_id` and ACL group tags: ingestion with backpressure, chunking experiments, local embeddings + migration, pgvector HNSW + BM25 hybrid + RRF + cross-encoder reranking, LangGraph corrective/self-RAG, plus LlamaIndex (Tier S) and Haystack (Tier A) sprints.

## Required Artifacts (checked by `make check-p3`)
- `products/knowledge/` (ingestion pipeline, hybrid retriever with ACL filter, corrective RAG graph, delete propagation)
- `sprints/llamaindex/` and `sprints/haystack/` rebuilding the same pipeline
- `evals/rag_golden.json` (50-question golden set with gold chunk IDs)
- `tests/test_phase3.py` (includes ACL isolation test proving tenant/group B cannot retrieve A's chunks, plus RAG metric table)

## Verification
- `make check-p3` (or `make eval-rag`) exits 0.
