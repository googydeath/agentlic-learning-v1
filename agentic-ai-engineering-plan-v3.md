# Agentic AI Engineering — v3 Plan (all major frameworks & trends, $0 budget)

> **What changed from [v2](agentic-ai-engineering-plan-v2.md):**
> 1. **Goal is now *mastery of the whole ecosystem*.** v2 had you go deep on 1–2 frameworks and skim the rest. v3 gives every major framework its own **mastery sprint**, placed in the phase where it naturally belongs (LlamaIndex in RAG, CrewAI in multi-agent, and so on).
> 2. **$0 budget.** Every paid service is replaced with local open-source software or a free tier. Free-tier rate limits become a *training feature*: they force you to build real backpressure and fallback logic.
> 3. **Trends v2 left out:** LlamaIndex, Haystack, Microsoft Agent Framework (AutoGen + Semantic Kernel), Strands, smolagents, Mastra/Vercel AI SDK (TypeScript), AG-UI, memory frameworks (Letta, Mem0, Zep), OpenHands, spec-driven development (spec-kit), browser/computer-use agents, voice agents, model serving and fine-tuning.
>
> **Honest cost of "master everything":** ~420 hours (v2 was ~285). That's about **35 weeks at 12 h/week** or **70 days at 6 h/day**. Treat "mastery" as a checklist you can verify (below), not a feeling.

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
| 4 | **GitHub Models** (free with a GitHub account) | another fallback pool; OpenAI-compatible | per-model daily caps |
| 5 | Others to evaluate: Mistral free tier, Cloudflare Workers AI daily free allotment, NVIDIA NIM trial credits, Hugging Face Inference free credits | rotation pool | |

> [!WARNING]
> **Free tiers are not private.** Several free LLM tiers allow the provider to train on or review your prompts. Rule for this whole plan: **real or sensitive data → local models only.** Synthetic or public data → free cloud tiers. Enforce this in code: the Phase 11 `local_only` tenant flag also protects *you*.

> [!TIP]
> **Rate limits as a chaos lab.** Free tiers give you real 429s, real `retry-after` headers and real daily quota exhaustion, for free. The gateway, backpressure and fallback work in Phases 6–7 gets tested against real limits, not just a fake provider.

### 1.2 Free infrastructure map

| Need | Free option (primary) | Backup | Card required? |
|---|---|---|---|
| Everything during dev | **Your Mac**: Docker Compose + kind/k3d | GitHub Codespaces free monthly hours | No |
| Always-on "production" host | **Oracle Cloud Always Free** Ampere ARM VM running k3s (shape limits have changed before; check current) | GCP free-tier e2-micro (too small for the full stack) | Yes (verification only) |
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

### 2.1 Mastery checklist (applies to every framework sprint)
A framework counts as *mastered* only when all 7 items are done and committed:

1. **Reference task:** implement the shared *support-ticket triage agent* (KB search tool → classify → draft reply → human approval).
2. **Signature feature, in depth:** build the one thing the framework is known for (e.g. LangGraph interrupts + time travel, DSPy optimizers, CrewAI flows).
3. **Trace it** in Phoenix/Langfuse with OpenTelemetry.
4. **Eval it** on the shared 20-case triage set → a row in `docs/framework-scoreboard.md` (pass rate, p95 latency, tokens, lines of code).
5. **Break it:** find and write down 3 failure modes (state loss, tool-error handling, retries, context blow-up, rate-limit behaviour).
6. **Internals note (1 page):** execution model, state model, extension points, lock-in, "I'd pick it when…".
7. **Teach-back:** a 5-minute recorded explanation or a short blog post.

### 2.2 Ecosystem map and depth tiers

| Tier | Meaning | Items |
|---|---|---|
| **S: production depth** (used in the capstone platform) | full checklist + used in real code | LangGraph, LangChain v1, Pydantic AI, LlamaIndex, Temporal, MCP, LiteLLM, Phoenix/Langfuse, pgvector |
| **A: mastery sprint** | full checklist | LangSmith, LangGraph Platform, LangMem, Haystack, OpenAI Agents SDK, Google ADK, Claude Agent SDK, Microsoft Agent Framework, Strands Agents, smolagents, CrewAI, DSPy, Mastra or Vercel AI SDK (TS), A2A, AG-UI, OpenHands, Ragas/DeepEval/promptfoo |
| **B: working knowledge** | reference task + internals note | Agno, Letta, Mem0, Zep/Graphiti, Instructor/Outlines, Restate, DBOS, Inngest, Qdrant/Chroma/Pinecone, NeMo Guardrails/Guardrails AI/Llama Guard, Inspect AI, garak, Browser Use/Stagehand/Playwright MCP, Pipecat/LiveKit Agents, spec-kit, Aider/OpenCode/Cline/mini-swe-agent, vLLM, llama.cpp/MLX, Unsloth |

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

**One platform, two products** (same as v2):
- **Product A, Enterprise Knowledge Agent:** smart RAG, permission-aware retrieval, PII handling (the FDE story).
- **Product B, Software Factory:** spec → plan → parallel coding agents → verification gate → PR (the swarm story).

**Repo layout (`./agent-platform/` — already scaffolded):**
```
agent-platform/
  Makefile  compose.yaml  litellm.config.yaml  pyproject.toml
  src/agent_platform/  # config, gateway (privacy guard), telemetry, starter mcp_server
  scripts/             # smoke.py, smoke_free.py, gen_prompt.py, init-pg.sql
  checks/              # run_check.py (automated checkers for Phases 0..15)
  specs/               # phase-00.md .. phase-15.md (code-generation specs)
  products/knowledge/  # Product A (generated in Phase 3+)
  products/factory/    # Product B (generated in Phase 9+)
  sprints/<framework>/ # one folder per framework mastery sprint
  evals/               # shared golden sets + graders
  deploy/helm/  deploy/terraform/
  docs/                # framework-scoreboard.md, internals notes, ADRs, THREAT_MODEL.md, runbooks
```

### How to work (Agent-Driven — you do NOT hand-write the code)
You own the architecture, verification, breaking things, and teach-back; your coding agent writes the code:
1. **Generate code:** run `make prompt-pN` (prints a ready-to-paste prompt built from `specs/phase-NN.md`) and give it to your coding agent — **or** connect your agent to the built-in starter MCP server (`make mcp`) so it can call `get_phase_spec(N)` and `run_phase_check(N)` directly.
2. **Verify automatically:** run `make check-pN` (or `make check-all` for the 16-phase table).
3. **Own the mastery:** inspect the diff, run the failure/chaos experiments yourself, write the 1-page internals note, and record a 5-minute teach-back.

### Starter MCP Server (built in from Phase 0)
`agent-platform/src/agent_platform/mcp_server.py` (run with `make mcp`) exposes `list_phases`, `get_phase_spec`, `run_phase_check`, `platform_health`, and `local_chat` over stdio MCP right away. Phase 4 then extends MCP with Product A's authenticated RAG search (streamable HTTP + Keycloak OAuth + tool-descriptor hash pinning).

---

### Phase 0 — Zero-cost local platform bootstrap (12h)
- `uv` project (Python 3.12), ruff, pytest, pre-commit, Makefile.
- `compose.yaml` profile `core`: Postgres+pgvector, Redis, LiteLLM, Phoenix.
- Ollama: one tool-calling chat model, one embedding model (pick current ones from the Ollama library).
- Create free accounts and keys: Google AI Studio, Groq, OpenRouter, GitHub Models. Store them in `.env` (gitignored).
- `litellm.config.yaml`: aliases `local/chat`, `local/embed`, `free/smart` (Gemini → Groq → OpenRouter → GitHub Models fallback chain), `free/fast`.
- A **data-classification header**: requests tagged `sensitive` may only route to `local/*` (enforced in LiteLLM config or a pre-call hook).

**Definition of done:** with Wi-Fi off, `make smoke` → local chat + embed into pgvector + trace in Phoenix. With Wi-Fi on, `make smoke-free` hits each free provider once and prints which ones answered.

---

### Phase 1 — Fundamentals from scratch (22h)
- Raw OpenAI-compatible SDK only: chat, streaming SSE, structured outputs with validation retry; then the same thing with **Instructor** and **Outlines** (constrained decoding on the local model).
- Tool registry, JSON-schema tool specs, parallel tool calls, error-as-observation.
- Agent loop with max steps, token budget and "$" budget. Track *virtual* dollars at list prices even though you pay $0, so you learn cost accounting.
- Context: truncation vs. summarizing compaction; keep the static prefix stable for prompt caching.
- Decoding AI *Building a Coding Agent From Scratch*, lessons 1–4, run against `free/smart`.
- Read: Anthropic "Building effective agents", "Effective context engineering", "Effective harnesses for long-running agents".

**Definition of done:** `make test-p1`: 10 scripted tasks pass; the runaway loop gets killed by the budget; the prefix-stability test passes.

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
- **Temporal, Tier S (18h):** v1 Block D. Workflows for ingestion and factory jobs, idempotent activities, signals for human approval, workflow versioning, randomized SIGKILL tests, full stack restart test. Pydantic AI's Temporal integration.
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
