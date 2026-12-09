# Agentic AI Engineering Plan (all major frameworks & trends, $0 budget)

> **Plan overview:**
> 1. **Full ecosystem mastery:** Every major framework gets its own **mastery sprint**, placed in the phase where it naturally belongs (LlamaIndex in RAG, CrewAI in multi-agent, and so on).
> 2. **$0 budget:** Every paid service is replaced with local open-source software or a free tier. Free-tier rate limits become a *training feature*: they force you to build real backpressure and fallback logic.
> 3. **Production + FDE scope:** Covers RAG, auth/tenancy, privacy/PII, backpressure, durable execution, swarms & software factory, MCP/A2A/AG-UI, memory, browser/voice agents, guardrails, CI evals, serving/fine-tuning, free cloud deployment, and a full FDE capstone simulation.
>
> **Time budget:** ~420 hours — about **35 weeks at 12 h/week** or **70 days at 6 h/day**. Treat "mastery" as a checklist you can verify (below), not a feeling.

---

## End-to-End System Architecture (Start → Production)

Every phase adds one production layer to the same `agent-platform/` system:

```mermaid
flowchart TB
  subgraph Clients["1. Clients & Interfaces (Phases 4, 10, 15)"]
    UI["Web UI (AG-UI / Vercel AI SDK)"]
    Voice["Voice Agent (Pipecat / Whisper / TTS)"]
    Browser["Browser Agent (Playwright MCP)"]
    IDE["Coding Agent / IDE (MCP Client)"]
  end

  subgraph Edge["2. Edge, Auth & Backpressure (Phases 6, 11, 14)"]
    CF["Cloudflare Tunnel / k3s Ingress"]
    Auth["Keycloak OIDC + JWT + RBAC + OBO Scopes"]
    BP["Rate Limiter (Redis) + Bounded Queue + 429 Load Shedding"]
    Priv["Presidio PII Redaction + Input/Output Guardrails"]
  end

  subgraph Orchestration["3. Durable Execution & Agent Products (Phases 1, 2, 3, 7, 9)"]
    Temp["Temporal Workflows (Idempotent Activities, Signals, Versioning)"]
    ProdA["Product A: Enterprise Knowledge Agent\n(Smart RAG, ACLs, Citations, Memory)"]
    ProdB["Product B: Software Factory\n(Spec -> Planner -> Parallel Coder Swarm -> Verify -> PR)"]
    Sandbox["Isolated Git Worktree + No-Network Docker Sandboxes"]
  end

  subgraph Protocols["4. Protocols & Tooling (Phases 0, 4)"]
    MCP["MCP Servers (OAuth 2.1, Tool Scopes, Hash Pinning)"]
    A2A["A2A Agent Cards & Cross-Agent Delegation"]
  end

  subgraph Gateway["5. Zero-Cost Model Gateway & Serving (Phases 0, 6, 13)"]
    Lite["LiteLLM Proxy (Pinned v1.113.0, Budgets, Fallbacks, Semantic Cache)"]
    Local["Local Ollama / MLX (gemma4:12b, nomic-embed, LoRA — Private)"]
    Cloud["Free Cloud Ladder (Gemini -> Groq -> OpenRouter -> Mistral — Synthetic Only)"]
  end

  subgraph Data["6. Data, Vectors & Memory (Phases 3, 5, 6)"]
    PG["Postgres + pgvector (HNSW, BM25, Transactional Outbox, Row-Level Security)"]
    Redis["Redis (Rate Limits, Queues, Semantic Cache)"]
    Mem["Long-Term Memory (LangMem / Letta / Mem0 / Zep)"]
  end

  subgraph Ops["7. Observability, Evals & CI/CD (Phases 0, 2, 11, 12, 14)"]
    Obs["OpenTelemetry -> Arize Phoenix / Langfuse / Grafana"]
    Eval["Evals (Ragas, DeepEval, promptfoo, DSPy, pass@k & pass^k)"]
    CI["GitHub Actions (Locked Checks, Eval Gate, Helm/Terraform Canary)"]
  end

  UI & Voice & Browser & IDE --> CF --> Auth --> BP --> Priv --> Temp
  Temp --> ProdA & ProdB
  ProdB --> Sandbox
  ProdA & ProdB --> MCP & A2A
  ProdA & ProdB --> Lite
  Lite -- "sensitive=True" --> Local
  Lite -- "synthetic fallback" --> Cloud
  ProdA --> PG & Mem
  BP & Lite --> Redis
  Temp --> PG
  Temp & Lite & ProdA & ProdB -. "OTel spans" .-> Obs
  Obs -. "traces" .-> Eval --> CI
```

## Overall Concepts You Will Learn (Start to Finish)

| Pillar | Core Concepts | Built & Proven In |
|---|---|---|
| **1. Agent Fundamentals & Harness Engineering** | Raw LLM loops, structured outputs, tool calling, parallel tools, step/token/dollar budgets, context compaction, prompt-cache prefix stability, permission rules | Phases 0, 1 |
| **2. Frameworks & Ecosystem Fluency** | LangChain v1, LangGraph, Pydantic AI, LlamaIndex, Haystack, OpenAI Agents SDK, Google ADK, Claude Agent SDK, Microsoft Agent Framework, Strands, smolagents, CrewAI, Mastra/Vercel AI SDK, OpenHands — plus knowing *when to pick which* | Phases 2, 3, 8, 9 |
| **3. Smart RAG, Vectors & Memory** | Document parsing, chunking experiments, local embeddings + migrations, pgvector HNSW + BM25 hybrid search, Reciprocal Rank Fusion, cross-encoder reranking, ACL-filtered retrieval, corrective/self-RAG, short/long-term agent memory & deletion | Phases 3, 5 |
| **4. Modern Protocols & Multimodal Interfaces** | MCP (SDK v2, streamable HTTP, OAuth 2.1, tool-descriptor hash pinning), A2A agent discovery/delegation, Agent Skills, AG-UI streaming frontends, browser automation agents, real-time local voice agents (STT → LLM → TTS + barge-in) | Phases 0, 4, 10 |
| **5. Multi-Agent Systems, Swarms & Software Factory** | Supervisor, swarm/handoffs, critic/debate, map-reduce, spec-driven development, parallel coding agents in isolated sandboxes/worktrees, merge coordination, deterministic verification gates, measuring when multi-agent loses | Phase 9 |
| **6. Production Systems & Durability** | OIDC/JWT auth (Keycloak), RBAC, Postgres Row-Level Security, on-behalf-of agent tokens, Redis rate limiting, bounded queues, 429/503 load shedding, circuit breakers, semantic caching, transactional outbox, Temporal durable workflows, idempotency keys, workflow versioning, SIGKILL chaos testing | Phases 6, 7 |
| **7. Security, Privacy & Evals (LLMOps)** | Threat modeling (lethal trifecta, STRIDE), prompt-injection defenses by architecture, red-teaming (promptfoo, garak), Presidio PII redaction/pseudonymization, `local_only` data residency, right-to-delete across all stores, guardrails, trace error analysis, calibrated LLM-as-judge, pass@k vs pass^k, CI eval gates, DSPy optimization | Phases 1, 11, 12 |
| **8. Serving, Deployment & FDE Delivery** | Local serving (Ollama/llama.cpp/MLX), vLLM on free GPUs, Unsloth LoRA fine-tuning, multi-arch containers, Kubernetes (kind + Oracle Free k3s), Helm, Terraform/OpenTofu, KEDA autoscaling, canary deploys & rollbacks, SLOs/runbooks, customer discovery → VPC POC → shadow mode → exec readout | Phases 13, 14, 15 |

---

---

## Part 1 — The $0 strategy

### 1.1 Free LLM ladder (route everything through LiteLLM)
LiteLLM tries providers in order. When one returns 429 or its quota runs out, it falls back to the next.

| Rung | Provider | Use for | Notes (check current limits; free tiers change often) |
|---|---|---|---|
| 0 | **Ollama, local** (~7–8B tool-calling model, 4-bit) + local embeddings + local reranker | default for dev loops, embeddings, cheap roles, all private data | unlimited, offline; quality ceiling is lower |
| 1 | **Google AI Studio (Gemini API) free tier** | stronger reasoning, judges, coding agents | no card needed; Flash-class models; low requests/minute (RPM) and daily caps. **Free-tier prompts may be used to improve Google's products, so send synthetic data only** |
| 2 | **Groq free tier** | fast open models (Llama/Qwen-class), Whisper speech-to-text | daily request/token caps per model |
| 3 | **OpenRouter `:free` models** | variety; trying new open models | very low daily cap without a credit purchase |
| 4 | **Mistral free tier** | another fallback pool; OpenAI-compatible via LiteLLM | per-minute/daily caps; free tier may train on prompts (synthetic data only) |
| 5 | Others to evaluate: Cloudflare Workers AI daily free allotment, NVIDIA NIM trial credits, Hugging Face Inference free credits | rotation pool | |

> [!WARNING]
> **Free tiers are not private.** Several free LLM tiers allow the provider to train on or review your prompts. Rule for this whole plan: **real or sensitive data → local models only.** Synthetic or public data → free cloud tiers. Enforce this in code: the Phase 11 `local_only` tenant flag also protects *you*.

> [!TIP]
> **Rate limits as a chaos lab.** Free tiers give you real 429s, real `retry-after` headers and real daily quota exhaustion, for free. The gateway, backpressure and fallback work in Phases 6–7 gets tested against real limits, not just a fake provider.

### 1.2 Free infrastructure map

| Need | Free option (primary) | Backup | Card required? |
|---|---|---|---|
| Everything during dev | **Your Mac**: Docker Compose + kind/k3d | GitHub Codespaces free monthly hours | No |
| Always-on "production" host | **Oracle Cloud Always Free** Ampere ARM VM (**2 OCPUs / 12 GB RAM**, down from the older 4/24 limit) running k3s | GCP free-tier e2-micro (too small for the full stack) | Yes (verification only) |
| Serverless API demo | **Google Cloud Run free tier** | Hugging Face Spaces (CPU), Render/Koyeb free | GCP: yes |
| Public URL for a local demo | **Cloudflare Tunnel** (free) | Tailscale Funnel | No |
| Managed Postgres + pgvector | **Neon** or **Supabase** free tier | self-hosted on Oracle VM | No |
| Vector DB (managed comparison) | **Qdrant Cloud** free cluster | Pinecone starter, Chroma local | No |
| Redis | **Upstash** free | self-hosted | No |
| Durable execution | **Temporal self-hosted** (Temporal Cloud has no free tier) | Restate / DBOS / Inngest dev servers | No |
| Tracing / LLMOps | **Phoenix** & **Langfuse** self-hosted (unlimited) | **Langfuse Cloud Hobby** & **LangSmith Developer** free tiers | No |
| Metrics / logs | **Grafana Cloud** free tier, or self-hosted Prometheus + Grafana | | No |
| CI/CD + registry | **GitHub Actions** (free for public repos) + **GHCR** | | No |
| GPU (vLLM, fine-tuning) | **Google Colab** free GPU, **Kaggle** free weekly GPU hours | Modal free monthly credits (verify) | Colab/Kaggle: no |
| Code sandboxes | **Docker** locally (no network, no credentials) | E2B / Daytona free tiers | No |
| Identity provider | **Keycloak** self-hosted | Auth0 / Clerk free dev tiers | No |
| IaC | **Terraform/OpenTofu** (Oracle + GCP providers) | | — |

> [!CAUTION]
> For any account that asks for a card (Oracle, GCP): stay on **Always Free / free-tier resources only**, set a **$1 budget alert**, never click "upgrade", and run `terraform destroy` after demos. On GCP, delete the project when you finish Phase 14.

### 1.3 Your machine
M2 Pro, 16 GB, Docker, Ollama, uv are all present. Give Docker ~6–8 GB. Run Ollama natively for the Metal GPU. Use compose **profiles** so only the services a phase needs are running. Pin Python **3.12** via `uv` (your system Python is 3.14).

---

## Part 2 — What "mastery" means here

### 2.1 Mastery checklists (Agent Frameworks vs. Infra/Eval Tools)
Not every tool is an agent framework (you can't build a triage agent "in" `pgvector`, `LiteLLM`, or `Ragas`), so the scoreboard splits into two tracks:

**A) Agent Frameworks (7-item checklist):**
1. **Reference task:** implement the shared *support-ticket triage agent* (KB search tool → classify → draft reply → human approval).
2. **Signature feature, in depth:** build the one thing the framework is known for (e.g. LangGraph interrupts + time travel, CrewAI flows).
3. **Trace it** in Phoenix/Langfuse with OpenTelemetry.
4. **Eval it** on the shared 20-case triage set → a row in `docs/framework-scoreboard.md` (pass rate, p95 latency, tokens, lines of code).
5. **Predict & break it:** write down how you predict it will fail *before* running the test, then verify 3 real failure modes (state loss, tool-error handling, retries, context blow-up, rate-limit behaviour).
6. **Internals note (1 page):** execution model, state model, extension points, lock-in, "I'd pick it when…".
7. **Teach-back (6 core frameworks only):** a 5-minute recorded explanation or short blog post — required only for **LangGraph, Pydantic AI, LlamaIndex, OpenAI Agents SDK, Google ADK, and CrewAI** (6 total, not 26).

**B) Infra, Protocol & Eval Tools (3-item practical checklist):**
1. **Integrated** into `agent-platform/` (working code, not just a hello-world).
2. **Tested / benchmarked** with a reproducible `make` check or experiment table.
3. **Failure mode noted** (one concrete outage/limit scenario you observed and documented).

### 2.2 Ecosystem map and depth tiers

| Track | Items |
|---|---|
| **Agent Frameworks — Core 6 (all 7 items incl. teach-back)** | LangGraph, Pydantic AI, LlamaIndex, OpenAI Agents SDK, Google ADK, CrewAI |
| **Agent Frameworks — Sprint (items 1–6)** | LangChain v1, Haystack, Claude Agent SDK, Microsoft Agent Framework, Strands Agents, smolagents, Mastra / Vercel AI SDK (TS), OpenHands |
| **Infra, Protocol & Eval Tools (3-item checklist)** | Temporal, MCP (SDK v2 / 2025-11 spec), A2A, AG-UI, LiteLLM (version-pinned), Phoenix / Langfuse, LangSmith, pgvector / Qdrant, DSPy, Ragas / DeepEval / promptfoo, Presidio, LangMem / Letta / Mem0 / Zep |
| **Optional / Language Note** | Python is primary; TypeScript appears in Phases 4 & 8 (AG-UI / Mastra / Vercel AI SDK). If targeting infra-heavy FDE roles, optionally port one MCP server or gateway worker to **Go** after Phase 6. |

> [!NOTE]
> Coding-agent CLIs and the free route: OpenHands, OpenCode, Aider, Cline and mini-swe-agent accept any OpenAI-compatible endpoint, so point them at your LiteLLM free ladder. Gemini CLI works with a free AI Studio API key (tight limits). Claude Code and the Claude Agent SDK expect Anthropic's API. LiteLLM can expose an Anthropic-compatible endpoint that routes to other models; **check that this works with the current versions**, and expect lower quality than with Claude models. Codex CLI needs a paid plan or API key; study its design from docs and source.

---

## Part 3 — Phases

| # | Phase | Hours | Framework sprints inside | Proof |
|---|---|---|---|---|
| 0 | Zero-cost local platform bootstrap | 12 | LiteLLM, Ollama, Phoenix | `make smoke` passes offline |
| 1 | Fundamentals from scratch | 22 | Instructor, Outlines | raw agent loop + budgets |
| 2 | Core frameworks & observability | 36 | LangChain v1, LangGraph, Pydantic AI, LangSmith, Langfuse | scoreboard rows 1–3 |
| 3 | Smart RAG & vectorization | 40 | LlamaIndex, Haystack, Qdrant/Chroma | `make eval-rag` table |
| 4 | Protocols & agent UIs | 20 | MCP, A2A, AG-UI, Agent Skills, Vercel AI SDK/CopilotKit | authenticated MCP + streaming UI |
| 5 | Memory & context engineering | 12 | LangMem, Letta, Mem0, Zep/Graphiti | memory eval |
| 6 | Production backend | 30 | LiteLLM (deep), Keycloak | `make load`, tenancy test |
| 7 | Durable execution | 28 | Temporal, LangGraph Platform, Restate/DBOS/Inngest | `make chaos-durable` |
| 8 | Vendor agent SDKs | 30 | OpenAI Agents SDK, Google ADK, Claude Agent SDK, MS Agent Framework, Strands, smolagents, Mastra | scoreboard complete |
| 9 | Multi-agent, swarms & software factory | 40 | CrewAI, LangGraph supervisor/swarm, ADK multi-agent, OpenHands, spec-kit, coding CLIs | `make factory` |
| 10 | Browser, computer-use & voice agents | 16 | Browser Use, Playwright MCP, Pipecat/LiveKit | web task + voice demo |
| 11 | Security, privacy & guardrails | 24 | Presidio, NeMo/Guardrails AI, Llama Guard, promptfoo, garak | `make test-security`, `make test-privacy` |
| 12 | Evals, LLMOps & prompt optimization | 26 | Ragas, DeepEval, promptfoo, Inspect AI, DSPy | CI eval gate |
| 13 | Model serving & fine-tuning (free GPU) | 14 | vLLM, llama.cpp/MLX, Unsloth | served LoRA model behind LiteLLM |
| 14 | Deploy to production for free | 30 | k3s, Helm, Terraform/OpenTofu, GitHub Actions, KEDA | live URL + canary + rollback |
| 15 | FDE capstone simulation | 22 | everything | case study package |
| — | Buffer | 18 | | |
| | **Total** | **~420** | | |

```mermaid
flowchart LR
  P0[0 Bootstrap] --> P1[1 Fundamentals] --> P2[2 Core frameworks]
  P2 --> P3[3 Smart RAG] --> P4[4 Protocols & UI] --> P5[5 Memory]
  P2 --> P6[6 Backend] --> P7[7 Durable]
  P5 --> P8[8 Vendor SDKs]
  P7 --> P8 --> P9[9 Swarms & factory] --> P10[10 Browser & voice]
  P10 --> P11[11 Security & privacy] --> P12[12 Evals & LLMOps]
  P12 --> P13[13 Serving & fine-tune] --> P14[14 Free deploy] --> P15[15 FDE capstone]
```

**One platform, two products:**
- **Product A, Enterprise Knowledge Agent:** smart RAG, permission-aware retrieval, PII handling (the FDE story).
- **Product B, Software Factory:** spec → plan → parallel coding agents → verification gate → PR (the swarm story).

**Repo layout (`./agent-platform/` — already scaffolded):**
```
agent-platform/
  Makefile  compose.yaml  litellm.config.yaml  pyproject.toml
  src/agent_platform/  # config, gateway (privacy guard), telemetry, starter mcp_server
  scripts/             # smoke.py, smoke_free.py, gen_code.py, gen_prompt.py, init-pg.sql
  checks/              # run_check.py + .checksums.sha256 (read-only protected graders)
  specs/               # phase-00.md .. phase-15.md (code-generation specs)
  products/knowledge/  # Product A (generated in Phase 3+)
  products/factory/    # Product B (generated in Phase 9+)
  sprints/<framework>/ # one folder per framework mastery sprint
  evals/               # shared golden sets + graders
  deploy/helm/  deploy/terraform/
  docs/                # framework-scoreboard.md, internals notes, ADRs, THREAT_MODEL.md, runbooks
```

### How to work (Agent-Driven — with anti-self-grading safeguards)
You own the architecture, verification, failure predictions, and teach-back; your coding agent writes most of the code:
1. **Hand-write Phase 1:** write the core agent loop (`raw_agent.py`) yourself so you actually internalize the harness fundamentals before delegating later phases.
2. **Generate code (Phases 2–15):** run `make gen-pN` (automated LiteLLM generation) or `make prompt-pN` (prints a ready-to-paste prompt for your coding agent), **or** connect your agent to the starter MCP server (`make mcp`) so it can call `get_phase_spec(N)`.
3. **Protect the graders:** `checks/` is locked read-only (`make lock-checks`), blocked in `gen_code.py`, and checksum-verified in GitHub Actions CI (`.github/workflows/ci.yml`) so an agent cannot edit its own tests.
4. **Verify & learn:** run `make check-pN`, inspect the diff, **predict how it will fail before running break-it tests**, write the 1-page internals note, and complete the 6 core teach-backs.
5. **Re-baseline hours:** the ~420h estimate is uncalibrated for an agent-driven workflow. Time Phases 0 and 1, then adjust the remaining phase budgets based on your real velocity.

### Starter MCP Server (built in from Phase 0)
`agent-platform/src/agent_platform/mcp_server.py` (run with `make mcp`, built on MCP SDK v2 `MCPServer`) exposes `list_phases`, `get_phase_spec`, `run_phase_check`, `platform_health`, and `local_chat` over stdio MCP right away. Phase 4 then extends MCP with Product A's authenticated RAG search (streamable HTTP, OAuth 2.1, SEP-986 naming, elicitation/tasks, and tool-descriptor hash pinning).

---

### Phase 0 — Zero-cost local platform bootstrap (12h)
- `uv` project (Python 3.12), ruff, pytest, Makefile (supports `CONTAINER_RUNTIME=docker` or `podman`).
- `compose.yaml` profile `core`: Postgres+pgvector, Redis, version-pinned LiteLLM, Phoenix.
- Ollama: one tool-calling chat model (`gemma4:12b`), one embedding model (`nomic-embed-text`).
- Optional free accounts and keys: Google AI Studio, Groq, OpenRouter, Mistral. Store them in `.env` (gitignored).
- `litellm.config.yaml`: aliases `local/chat`, `local/embed`, `free/smart` (Gemini → Groq → OpenRouter → Mistral → local fallback chain), `free/fast`.
- Privacy routing guardrail: `sensitive=True` requests are blocked from leaving `local/*` in code.

**Definition of done:** with Wi-Fi off, `make check-p0` passes (unit tests + local chat + pgvector embed + Phoenix trace + starter MCP server). Run `make lock-checks` to protect `checks/`.

---

### Phase 1 — Fundamentals & harness engineering from scratch (22h — hand-write core loop)
- **Hand-write** `src/agent_platform/raw_agent.py` (no framework): chat, streaming SSE, structured outputs with validation retry; then compare with **Instructor** and **Outlines** (constrained decoding on the local model).
- Harness engineering: tool registry, JSON-schema tool specs, parallel tool calls, error-as-observation, permission rules (allow/ask/deny), max steps, token budget, and virtual-$ budget.
- Context engineering: truncation vs. summarizing compaction while keeping the static prompt/tool prefix byte-identical for prompt caching.
- **Early security check:** add a prompt-injection test where poisoned tool output attempts to trigger a disallowed tool call and assert the harness blocks it.
- Decoding AI *Building a Coding Agent From Scratch*, lessons 1–4, run against `free/smart`.
- Read: Anthropic "Building effective agents", "Effective context engineering", "Effective harnesses for long-running agents".

**Definition of done:** `make check-p1`: 10 scripted tasks pass; the runaway loop gets killed by the budget; prefix-stability and early prompt-injection tests pass. **Calibration checkpoint:** record actual hours for Phases 0–1 and re-estimate the rest of the plan.

---

### Phase 2 — Core frameworks & observability (36h)
| Sprint | Signature feature to build in depth | Hours |
|---|---|---|
| **LangChain v1** | `create_agent` + custom middleware (PII redaction, tool-call limits, model fallback), structured output, retrievers/tools abstractions, LCEL basics | 7 |
| **LangGraph** (Tier S) | StateGraph, reducers, subgraphs, `interrupt()` HITL, Postgres checkpointer, time travel/forking, streaming modes, `Send` map-reduce, functional API | 12 |
| **Pydantic AI** (Tier S) | typed deps, output validators, tool retries, model fallback, Logfire/OTel instrumentation | 7 |
| **LangSmith** (free dev tier) | tracing, datasets, experiments, prompt hub, annotation queues | 3 |
| **Langfuse** (self-hosted) vs. **Phoenix** | same traces in both; datasets, scores, prompt management | 4 |
| Write-up | scoreboard rows + 3 internals notes | 3 |

**Definition of done:** 3 frameworks pass the full mastery checklist; `make test-p2` prints the scoreboard.

---

### Phase 3 — Smart RAG & vectorization (40h) → Product A
Corpus: public docs from a real company or open-source project (PDF + HTML + markdown + CSV), tagged with `tenant_id` and ACL groups. **No private data**, since free LLM tiers may log it.

1. **Ingestion (6h):** Docling/Unstructured parsing (tables, headings), dedupe by hash, bounded queue + worker pool (ingestion backpressure).
2. **Chunking experiments (3h):** fixed, recursive, heading-aware/semantic, parent–child.
3. **Embeddings (3h):** 2 local models compared; batching; store the model version per chunk; re-embedding migration.
4. **Indexing (3h):** pgvector HNSW tuning, Postgres full-text/BM25, metadata filters, ACL filtering at query time.
5. **Retrieval quality (5h):** hybrid + Reciprocal Rank Fusion, local cross-encoder reranker, contextual retrieval, multi-query/HyDE.
6. **Agentic RAG (4h):** LangGraph corrective/self-RAG with citations, a groundedness check and a "can't answer" path.
7. **LlamaIndex sprint, Tier S (6h):** rebuild the pipeline with LlamaIndex (IngestionPipeline, node parsers, query engines, routers, sub-question engine, LlamaIndex Workflows). Compare it with the hand-built version.
8. **Haystack sprint, Tier A (3h):** the same pipeline as a Haystack pipeline; compare the composition model.
9. **Vector DB comparison (2h):** pgvector vs. Qdrant (local + free cloud) vs. Chroma: filtering, hybrid support, operations.
10. **Freshness + RAG evals (5h):** incremental re-index, delete propagation; 50-question golden set; recall@k, MRR, nDCG, faithfulness, citation accuracy.

**Optional:** GraphRAG/LightRAG on a subset; ColPali for scanned PDFs (free Colab GPU).

**Definition of done:** `make eval-rag` table (chunking × retrieval × framework); an ACL leak test passes.

---

### Phase 4 — Protocols & agent UIs (20h)
1. **MCP server (5h):** Product A search as an MCP server (Python SDK / FastMCP): tools, resources, prompts, streamable HTTP, **OAuth via Keycloak**, per-user tool scopes.
2. **MCP client (3h):** consume your server + 2 public MCP servers from LangGraph and Pydantic AI. **Pin tool-descriptor hashes** and require re-approval if they change.
3. **A2A (4h):** an Agent Card for the Knowledge Agent; another agent discovers it and delegates. Build one side in ADK (Phase 8 preview) for cross-framework interop.
4. **Agent Skills (2h):** package 2 skills; load on demand.
5. **AG-UI + agent frontends (6h):** stream agent state/events to a web UI. Build one with **Vercel AI SDK** or **CopilotKit (AG-UI)** in TypeScript, plus a quick **Chainlit/Streamlit** internal tool. Human-approval buttons wired to LangGraph interrupts.

**Definition of done:** an unauthenticated MCP call is rejected; a changed descriptor forces re-approval; the UI shows live tool calls and an approve/reject step.

---

### Phase 5 — Memory & context engineering (12h)
- Memory types: short-term (thread), long-term semantic/episodic/procedural.
- Sprints: **LangMem** (with LangGraph store), **Letta** (stateful agents, memory blocks), **Mem0**, **Zep/Graphiti** (temporal knowledge graph). All self-hosted with local models.
- Build a memory eval: 15 multi-session scenarios ("user said X three sessions ago"). Measure recall, staleness and wrong-memory rate.
- Privacy hook: memory deletion per user (used again in Phase 11).

**Definition of done:** a memory scoreboard + a choice of memory layer for Product A, with the reasoning written up.

---

### Phase 6 — Production backend: auth, tenancy, backpressure, gateway (30h)
- **AuthN/AuthZ (8h):** Keycloak OIDC, JWT validation, RBAC, **Postgres Row-Level Security**, service accounts, on-behalf-of downscoped tokens for agents.
- **Backpressure (10h):** per-tenant rate limits (Redis), bounded queues, **429/503 + `Retry-After` load shedding**, admission control, circuit breakers, SSE streaming with cancel-on-disconnect, deadline propagation.
- **LiteLLM deep dive (7h):** fallback chains across the free ladder, **per-provider RPM/TPM/daily quota tracking**, cooldowns, per-tenant virtual keys and budgets, response cache + semantic cache, cost attribution in traces.
- **Reliability (5h):** transactional outbox, idempotency keys; **k6/Locust** load test at 5× capacity.

**Definition of done:** `make load` shows bounded p95 + fast 429s; when Gemini's free quota runs out, traffic falls back to Groq/local with no user-visible errors; `make test-tenancy` passes.

---

### Phase 7 — Durable execution (28h)
- **Temporal (18h):** Self-hosted Postgres-backed Temporal Server + UI. Workflows for ingestion and factory jobs, idempotent activities, signals for human approval, workflow versioning, randomized SIGKILL tests, and full stack restart-survival test. Pydantic AI's Temporal integration.
- **LangGraph Platform / Server (4h):** run your graph on the free local dev server: threads, runs, background runs, cron, double-texting. Compare with Temporal.
- **Restate / DBOS / Inngest (4h):** the same 3-step workflow in each (free dev servers). Compare the programming models.
- **Comparison note (2h):** checkpointer vs. event history vs. durable functions: what survives a mid-step kill.

**Definition of done:** `make chaos-durable` passes 20 randomized kill runs in a row; durability comparison note committed.

---

### Phase 8 — Vendor agent SDKs (30h)
All run against the free ladder via LiteLLM or each provider's own free tier.

| Sprint | Signature feature | Hours |
|---|---|---|
| **OpenAI Agents SDK** | handoffs, guardrails, sessions, tracing processors (point at LiteLLM/other providers) | 5 |
| **Google ADK** | multi-agent hierarchies, workflow agents (sequential/parallel/loop), session/memory services, built-in eval, A2A; Gemini free tier | 6 |
| **Claude Agent SDK** | agent loop, subagents, hooks, permissions, skills, MCP (via LiteLLM Anthropic-compatible route; check it works) | 4 |
| **Microsoft Agent Framework** (successor to AutoGen + Semantic Kernel) | agents + graph workflows, multi-agent orchestration patterns | 5 |
| **Strands Agents** (AWS) | model-driven loop, tools, multi-agent swarm/graph; local/LiteLLM providers | 3 |
| **smolagents** (Hugging Face) | code agents (actions as Python), sandboxed execution | 3 |
| **Mastra** (TypeScript) | agents, workflows, memory, evals in TS | 4 |

**Definition of done:** `docs/framework-scoreboard.md` covers ≥14 frameworks with the full checklist for Tier A.

---

### Phase 9 — Multi-agent, swarms & the software factory (40h) → Product B
**Pattern sprints (12h):** the same task with each pattern; measure tokens, latency, quality:
- Supervisor / orchestrator-worker (LangGraph supervisor, ADK)
- **Swarm / handoffs** (LangGraph swarm, OpenAI Agents SDK, Strands swarm)
- **CrewAI** (crews + flows, Tier A)
- Critic/reviewer loop, debate + judge, map-reduce fan-out
- Write down *when multi-agent loses* (tokens vs. quality, error compounding).

**Software factory (22h):**
```mermaid
flowchart LR
  I[Issue] --> S[Spec agent: spec-kit style spec + acceptance tests]
  S --> H1{Human approves spec}
  H1 --> P[Planner: task DAG]
  P --> W1[Coder 1] & W2[Coder 2] & W3[Coder N]
  W1 & W2 & W3 --> V[Gate: tests fail-before/pass-after, lint, types, security scan]
  V -->|fail| P
  V --> R[Reviewer agent, read-only]
  R --> H2{Human approves PR}
  H2 --> PR[Idempotent PR activity]
```
- **Spec-driven development** with **GitHub spec-kit** conventions: spec → plan → tasks.
- **Workers:** (a) your own harness, (b) **OpenHands** (headless, via LiteLLM), (c) **mini-swe-agent / Aider / OpenCode**. Compare all three on the same issues.
- **Isolation:** git worktree + Docker sandbox per coder (no network, no credentials).
- **Merge coordination:** conflict detection, rebase or re-plan.
- **Free-tier reality:** cap parallelism at 2–3 coders, use a small toy repo, rely on gateway queuing. Handling the rate limits *is* part of the exercise.
- Runs as a Temporal workflow behind the Phase 6 gateway.

**Benchmark (6h):** 15 small issues with hidden tests. Compare single agent vs. factory vs. OpenHands on pass rate, virtual $/issue and wall-clock time.

**Definition of done:** `make factory ISSUE=...` produces a verified PR; benchmark table committed.

---

### Phase 10 — Browser, computer-use & voice agents (16h)
- **Browser agents (8h):** **Playwright MCP** (accessibility-tree based), **Browser Use**, **Stagehand** (TS). Task: log into a local demo app and complete a 5-step form. Measure success rate and flakiness; sandbox the browser; treat page content as untrusted (injection).
- **Voice agents (8h):** **Pipecat** or **LiveKit Agents** with a free/local pipeline: local Whisper (or Groq Whisper free) → LLM → local TTS (e.g. Piper/Kokoro). Measure turn latency; add barge-in (interruption). Put Product A behind a voice interface.

**Definition of done:** a browser task passes ≥8/10 runs; a voice demo video with latency numbers.

---

### Phase 11 — Security, privacy & guardrails (24h)
- **Threat model (4h):** `THREAT_MODEL.md` for both products (lethal trifecta, STRIDE, trust boundaries).
- **Architectural defenses (5h):** dual-LLM / plan-then-execute with locked tools, egress allow-lists, no secrets in sandboxes, least-privilege tool scopes per agent role.
- **Red-teaming (5h):** a hand-written injection suite (poisoned docs, issues, MCP output, web pages from Phase 10) + **promptfoo** red-team + **garak** scans against local models.
- **Privacy (6h):** **Presidio** redaction before cloud LLM / logs / traces / embeddings; reversible pseudonymization; `local_only` routing per tenant; retention; **right-to-delete** across Postgres, vectors, memory stores, caches and traces; an audit log.
- **Guardrails (4h):** compare **NeMo Guardrails**, **Guardrails AI** and a local **Llama Guard**-class classifier on the same attack set (block rate vs. false positives).

**Definition of done:** `make test-security` (blocked by architecture, not filters) and `make test-privacy` (seeded PII never reaches cloud requests, traces or logs; delete removes it everywhere).

---

### Phase 12 — Evals, LLMOps & prompt optimization (26h)
1. Error analysis: read 50+ traces → failure taxonomy.
2. Golden sets for triage, RAG, memory, factory, browser.
3. **Eval framework sprints:** **Ragas** (RAG), **DeepEval** (pytest-style), **promptfoo** (CI + config-driven), **Inspect AI** (agentic task evals). Pick one for CI and write down why.
4. LLM-as-judge calibrated against your labels (true-positive/true-negative rates), versioned judge prompts; use the Gemini free tier as judge, cross-checked with a local judge.
5. pass@k and pass^k; virtual cost/task; p95 latency.
6. **CI gate** in GitHub Actions: a fast subset runs on every PR (cached responses + local models keep it free); nightly full run.
7. Online evals on sampled traces; shadow mode; model-swap regression.
8. **DSPy sprint (Tier A):** optimize the triage classifier prompt with a DSPy optimizer; compare against the hand-written prompt on the golden set.

**Definition of done:** a deliberately bad prompt PR gets blocked by CI with a readable list of failing cases; DSPy before/after numbers committed.

---

### Phase 13 — Model serving & fine-tuning on free GPUs (14h)
- **Local serving (3h):** Ollama vs. llama.cpp server vs. **MLX** on your M2 Pro: tokens/sec, memory, quantization levels.
- **vLLM (5h)** on free Colab/Kaggle GPU: serve a small open model; learn continuous batching, KV cache, prefix caching, structured outputs; benchmark throughput; expose it temporarily via Cloudflare Tunnel and add it as a LiteLLM rung.
- **Fine-tuning (6h):** **Unsloth** LoRA/QLoRA on free Colab: fine-tune a small model on the triage classification task, using your golden-set format. Export to GGUF, run in Ollama, and compare against prompting and DSPy on the same eval.

**Definition of done:** a fine-tuned model served locally with an eval comparison table (prompted vs. DSPy vs. LoRA).

---

### Phase 14 — Deploy to production for free (30h)
1. **Containers (3h):** multi-stage, non-root, multi-arch (**ARM64** for Oracle Ampere + your Mac), Trivy scan, SBOM, push to GHCR.
2. **Local Kubernetes (6h):** kind/k3d + **Helm** chart (API, workers, LiteLLM, Phoenix, Temporal), probes, PodDisruptionBudgets, secrets.
3. **Free cloud cluster (8h):** **OpenTofu/Terraform** provisions an Oracle Always Free ARM VM → **k3s** → Helm deploy. Postgres on **Neon/Supabase free** (or in-cluster), Redis on **Upstash free**. Public HTTPS via **Cloudflare Tunnel**, so no paid load balancer.
4. **Serverless variant (3h):** deploy the stateless API to **Cloud Run free tier** and compare it with k3s (cold starts, limits, cost model).
5. **Autoscaling (3h):** **KEDA** scales workers on queue depth (on k3s).
6. **CI/CD (4h):** GitHub Actions: lint → unit → eval gate → build → deploy to staging namespace → smoke → manual promote → canary (Argo Rollouts or weighted routing) → automatic rollback.
7. **Operate (3h):** SLOs, Grafana Cloud free (or self-hosted) dashboards and alerts, 3 runbooks (free-quota exhaustion, provider outage, injection incident).

> [!NOTE]
> Oracle's free ARM capacity is often "out of capacity" in popular regions; retry or try another region. Idle Always Free instances can be reclaimed, so keep a small workload running or redeploy from Terraform (that's why it's all IaC).

**Definition of done:** a live public URL; recorded canary + forced rollback; `terraform destroy && terraform apply` rebuilds everything in under 30 minutes.

---

### Phase 15 — FDE capstone simulation (22h)
Fictional customer: *"Acme Insurance: adjusters query policy docs and auto-draft claim summaries."* Synthetic data only.
1. **Discovery (3h):** stakeholder map, workflow, success metrics, data inventory, compliance constraints → 2-page solution brief.
2. **Integration (6h):** 2 "customer systems" via MCP (a doc store + a ticketing system), SSO via a second Keycloak realm acting as the customer's identity provider.
3. **"Customer VPC" deploy (5h):** Product A into a separate k3s namespace with *config-only* changes (`local_only` residency, their IdP, their branding). Shadow mode on replayed queries.
4. **Readout (4h):** an eval report in business terms, a risk register, projected cost per query at list prices (and the $0 free-tier path), rollout plan, 10-slide deck, 5-minute demo video.
5. **Interview prep (4h):** practice out loud: support agent for 10k tenants; securing an agent with email access; cutting LLM cost 60%; debugging wrong RAG answers; safe model rollout; "which framework and why" (answer from your scoreboard).

---

## Part 4 — Portfolio at the end
- `agent-platform` public repo: `make up` locally; Helm + Terraform; live demo URL.
- `docs/framework-scoreboard.md` covering ~25 frameworks/tools, with internals notes and teach-back links.
- Experiment tables: RAG, memory, multi-agent patterns, factory benchmark, guardrails, prompted vs. DSPy vs. LoRA.
- `THREAT_MODEL.md`, chaos report, SLOs, runbooks, durability comparison.
- Demos: Knowledge Agent (ACL + PII + voice), Software Factory (parallel agents → PR), browser agent.
- FDE case-study package.

## If you fall behind (cut order)
1. Tier B items beyond the reference task
2. Phase 13 fine-tuning (keep local serving comparison)
3. Phase 10 voice (keep browser)
4. Cloud Run variant (keep k3s on Oracle)
5. Restate/DBOS/Inngest spikes (keep the comparison note from docs)

**Never cut:** local always-runnable rule, tracing, auth + RLS, backpressure load test, kill test + idempotency, PII/privacy test, threat model, CI eval gate, the free-ladder fallback.

## Zero-cost guardrails (checklist)
- [ ] `.env` gitignored; secret scanning (gitleaks) in pre-commit
- [ ] Billing budget alerts at $1 on every account that has a card
- [ ] No "upgrade/pay-as-you-go" clicks; Always Free shapes only
- [ ] Sensitive data → `local/*` only (enforced in code)
- [ ] Response caching on in dev + CI to save free quota
- [ ] Monthly check: did any free tier change its limits or terms? Update `litellm.config.yaml`

## Caveats
- Free-tier limits, terms and model lists change frequently, sometimes month to month. Everything in Part 1 is a starting point to verify, not a guarantee.
- "Mastery" here means the 7-item checklist plus production use for Tier S. Deeper expertise comes from shipping real systems on the job.
- Hours are estimates. Re-plan after Phases 3, 7 and 12.
