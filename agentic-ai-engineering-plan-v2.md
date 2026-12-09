# Agentic AI Engineering — v2 Plan (build-first, local end-to-end, production + FDE ready)

> **What changed vs `agentic-ai-engineering-plan-final.md`:** v1 went deep on one area (a durable coding-agent harness: Temporal, idempotency, chaos tests). It left out most of what a production or Forward Deployed Engineer (FDE) role needs: RAG, auth, privacy, backpressure, deployment, multi-agent/swarms, MCP/A2A, the LangChain family, and a local runbook. v2 keeps v1's strong parts and fills those gaps. Every phase ends with something that runs on **your laptop** and a test that proves it works.

---

## Part 1 — Review of v1

### Is v1 "just watch videos and read docs"?
**Partly.** Roughly 60% of v1's hours are building (Decoding AI course, the Temporal capstone, chaos tests). That's more hands-on than it looks. Your criticism is still fair in four ways:

1. **There is no local setup runbook.** v1 says "search Temporal docker-compose" and "check Phoenix docs" but never says *here is the stack, here is `make up`, here is how you know it works*.
2. **It depends on a cloud LLM throughout.** Nothing runs offline or on a local model, so you can't experiment cheaply.
3. **Many steps are just links to read** ("search the title…") without a concrete exercise attached.
4. **One narrow capstone.** An issue-to-PR bot is good for showing durability, but it doesn't show RAG, enterprise auth, or a customer-facing deployment, which is what FDE interviews probe.

### Coverage audit (v1 vs. what you listed + current trends)

| Topic | v1 coverage | Verdict |
|---|---|---|
| Agent loop / harness / context engineering | Strong (Decoding AI course, compaction, cache prefix) | ✅ Keep |
| Durable execution (Temporal) | Strong, maybe over-weighted (~27h + chaos) | ✅ Keep, trim ~30% |
| Evals (pass@k, pass^k, golden set) | Good | ✅ Keep, add judge calibration, CI gating, online evals |
| Prompt-injection security | Good (trifecta, OWASP) | ✅ Keep |
| Rate limiting / gateway | Good for outbound LLM calls | ⚠️ Partial: no inbound **backpressure** (bounded queues, load shedding, 429/503, circuit breakers, load tests) |
| **RAG / vectorizing / "smart RAG"** | One line in week 14 ("BM25 + pgvector") | ❌ Missing: ingestion, chunking, embeddings, reranking, agentic RAG, RAG evals |
| **Auth (authN/authZ)** | "Multi-tenant" mentioned, never built | ❌ Missing: OIDC, JWT, RBAC, Postgres RLS, MCP OAuth |
| **Privacy / PII / data governance** | None | ❌ Missing |
| **Production deployment** | Local Docker Compose only | ❌ Missing: k8s, IaC, CI/CD, canary, autoscaling, SLOs |
| **Multi-agent, swarms, software factory** | Subagents only | ❌ Missing as a topic |
| **MCP / A2A / Agent Skills** | MCP only as a security checklist | ❌ Missing as a build |
| **LangChain family** (LangChain, LangGraph, LangSmith, LangGraph Platform, LangMem) + other frameworks | ~9h of LangGraph | ❌ Too thin for the "lang*" ecosystem |
| Local models (Ollama, embeddings, rerankers) | None | ❌ Missing |
| LLM gateway (routing, fallbacks, budgets, semantic cache) | Hand-rolled token bucket only | ⚠️ Partial |
| Guardrails / red-teaming tools | None | ❌ Missing |
| FDE skills (discovery, POC, customer deployment, exec readout) | None | ❌ Missing |

### My recommendation
- **Don't try to master every framework.** Use one framework deeply (Pydantic AI + LangGraph). Learn the others through short **comparison spikes**: the same small task built in each one, plus a written comparison matrix. That's what interviewers actually test ("why X over Y?").
- **One platform, two products.** Build a single agent platform (auth, gateway, durability, observability, evals, security) and run two products on it:
  - **Product A, Enterprise Knowledge Agent:** smart RAG over customer docs with permission-aware retrieval and PII handling. This is the FDE story.
  - **Product B, Software Factory:** issue → spec → plan → parallel swarm of coding agents → verification gate → PR. This is the agentic/swarm story, and it grows out of v1's capstone.
- **Rule: always runnable locally.** From week 1, `make up && make smoke` must pass. Every phase adds a `make test-<phase>` that proves the new capability.

---

## Part 2 — The v2 Plan

### Budget and schedule

| Mode | Pace | Duration |
|---|---|---|
| Part-time | ~11 h/week | ~26 weeks |
| Intensive ("50-day plan") | ~6 h/day | ~50 working days |

**Total ≈ 285 hours** (estimate). API spend ≈ $150–350, most of it in Phases 7, 9 and 10. Local models keep everything else cheap. Time split: **≤25% reading, ≥75% building.**

### Phase map

| # | Phase | Hours | Product it feeds | Key proof (`make` target) |
|---|---|---|---|---|
| 0 | Local platform bootstrap | 10 | Platform | `make smoke` passes offline |
| 1 | LLM + agent fundamentals from scratch | 20 | Platform | raw agent loop with tools, structured output, budgets |
| 2 | Framework landscape (lang* and others) | 20 | Platform | same task in 6 frameworks + matrix |
| 3 | Smart RAG & vectorization | 32 | A | retrieval recall@10 and faithfulness on a golden set |
| 4 | Tools & protocols: MCP, A2A, Skills | 15 | A + B | authenticated MCP server used by your agent |
| 5 | Production backend: auth, tenancy, backpressure, gateway | 30 | Platform | k6 load test proves load shedding; tenant-isolation test |
| 6 | Durable execution (Temporal) | 22 | Platform | kill-at-every-step test, no duplicate side effects |
| 7 | Multi-agent, swarms & software factory | 32 | B | N parallel coding agents → verified PR |
| 8 | Security, privacy & guardrails | 22 | A + B | injection suite + PII-leak test pass |
| 9 | Evals & LLMOps | 22 | A + B | CI blocks a merge that regresses pass^k |
| 10 | Deploy to production (k8s, IaC, CI/CD, SLOs) | 28 | Platform | Helm deploy to local k8s + one cloud, canary |
| 11 | FDE capstone simulation | 20 | A | discovery doc → POC → shadow mode → exec readout |
| — | Buffer | 12 | | |

```mermaid
flowchart LR
  P0[0 Local stack] --> P1[1 Fundamentals] --> P2[2 Frameworks]
  P2 --> P3[3 Smart RAG] --> P4[4 MCP/A2A]
  P2 --> P5[5 Backend: auth, backpressure, gateway]
  P5 --> P6[6 Durable exec]
  P4 --> P7[7 Swarms & software factory]
  P6 --> P7
  P3 --> P8[8 Security & privacy]
  P7 --> P8 --> P9[9 Evals & LLMOps] --> P10[10 Deploy] --> P11[11 FDE capstone]
```

---

### Local stack (your machine: M2 Pro, 16 GB RAM, Docker, Ollama, uv already installed)

Everything runs locally. A cloud API is optional and used only where small local models aren't good enough (coding agents, final eval runs).

| Component | Runs where | Purpose |
|---|---|---|
| **Ollama** (native, *not* in Docker, so it can use the Metal GPU) | host | Local LLM (~7–8B, 4-bit quantized, tool-calling capable) + embedding model |
| **LiteLLM proxy** | compose | One OpenAI-compatible endpoint; routes `local/*` → Ollama and `cloud/*` → providers; budgets, fallbacks, caching |
| **Postgres + pgvector** | compose | App data, outbox, vectors, RLS |
| **Redis** | compose | Rate limits, semantic cache, queues |
| **Temporal + Temporal UI** (Postgres-backed) | compose | Durable workflows (Phase 6) |
| **Arize Phoenix** | compose | OTel tracing + evals (lightweight). Try Langfuse/LangSmith in Phase 2 for comparison |
| **Keycloak** | compose (profile `auth`) | OIDC identity provider (Phase 5) |
| **Presidio analyzer/anonymizer** | compose (profile `privacy`) | PII detection/redaction (Phase 8) |
| **Reranker** (cross-encoder via sentence-transformers) | in-process | Phase 3 |
| **kind or k3d** | host | Local Kubernetes (Phase 10) |

> [!IMPORTANT]
> **16 GB RAM is tight.** Give Docker Desktop ~6–8 GB. Run an 8B model at 4-bit (~5 GB), not larger. Use compose **profiles** so heavy services (Keycloak, Presidio, Temporal) only start when a phase needs them. Pin Python to **3.12** with `uv` (your system has 3.14, which some AI libraries may not support yet).

**Repo layout (create in Phase 0):**
```
agent-platform/
  Makefile               # up, down, smoke, test-<phase>, eval, load, chaos
  compose.yaml           # profiles: core, durable, auth, privacy, obs
  litellm.config.yaml    # local/* -> ollama, cloud/* -> providers, budgets
  platform/              # gateway client, auth, tenancy, otel, budgets
  products/knowledge/    # Product A: RAG agent
  products/factory/      # Product B: software factory
  spikes/frameworks/     # Phase 2 comparisons
  evals/                 # golden sets, graders, judge prompts
  deploy/helm/  deploy/terraform/
  docs/                  # ADRs, THREAT_MODEL.md, runbooks, comparison notes
```

---

### Phase 0 — Local platform bootstrap (10h)
**Build**
- `uv init`, Python 3.12, ruff, pytest, pre-commit.
- `compose.yaml` with the `core` profile: Postgres+pgvector, Redis, LiteLLM, Phoenix.
- Pull a local chat model and an embedding model into Ollama. Choose current tool-calling-capable models (check the Ollama library; this changes often).
- LiteLLM routes: `local/chat`, `local/embed`, `cloud/frontier`, with a per-key dollar budget.
- OTel setup emitting one span per request.

**Definition of done:** with Wi-Fi off, `make up && make smoke` calls the local model through LiteLLM, embeds a sentence into pgvector, and the trace appears in Phoenix.

---

### Phase 1 — LLM & agent fundamentals from scratch (20h)
**Build, with no framework (raw OpenAI-compatible SDK against LiteLLM):**
1. Chat, streaming (SSE), structured outputs (Pydantic schema + validation retry).
2. Tool calling: a tool registry, a JSON-schema tool spec, parallel tool calls.
3. The agent loop: max steps, token/dollar budget, stop conditions, error-as-observation.
4. Context management: truncation vs. summarization compaction; keep the cache prefix stable (from v1).
5. Decoding AI *Building a Coding Agent From Scratch*, lessons 1–4 (from v1). Run it against `local/chat` first, then `cloud/frontier`, and compare.

**Read (≈4h):** Anthropic "Building effective agents", "Effective context engineering", "Effective harnesses for long-running agents".

**Definition of done:** `make test-p1`. The raw agent solves 10 scripted tasks (e.g. calculator, file search, HTTP fetch against a mock). A runaway-loop test is killed by the budget. A compaction test proves the prefix stays unchanged.

---

### Phase 2 — Framework landscape: the "lang*" ecosystem and others (20h)
**One task, many frameworks.** Build a *"support-ticket triage agent"*: it reads a ticket, searches a small KB (a tool), classifies it, and drafts a reply that a human must approve.

| Spike | What to learn | Hours |
|---|---|---|
| **LangChain v1** (`create_agent` + middleware) | middleware model, tool abstractions, structured output | 2.5 |
| **LangGraph** | StateGraph, reducers, subgraphs, `interrupt()` HITL, Postgres checkpointer, time travel | 4 |
| **LangSmith** *and* **Langfuse** (self-hosted) vs. **Phoenix** | tracing UX, datasets, evals, prompt management | 2.5 |
| **LangGraph Platform/Server** (local dev server) + **LangMem** | deployment model, threads/runs API, long-term memory | 2 |
| **Pydantic AI** (main framework) | typed deps, tool retries, durable integration | 2.5 |
| **OpenAI Agents SDK** *or* **Google ADK** | handoffs, guardrails, sessions | 2 |
| **Claude Agent SDK** | harness-as-library, subagents, hooks, skills | 2 |
| **CrewAI** (optional: AutoGen/AG2, DSPy) | role-based crews; why many teams move off them | 1.5 |
| Write-up | comparison matrix | 1 |

**Deliverable:** `docs/framework-matrix.md` comparing each framework on control flow, state/durability, HITL, observability, lock-in, multi-agent support, local-model support, and "when I'd pick it". This matrix is what you'll draw on in interviews.

**Definition of done:** `make test-p2` runs the same 8 triage cases against every implementation and prints a pass-rate/latency/token table.

---

### Phase 3 — Smart RAG & vectorization (32h) → Product A
**Corpus:** a realistic mixed corpus (PDF handbooks, HTML docs, markdown, a CSV), e.g. a public company's docs or open-source project docs. Tag every document with `tenant_id` and an ACL group.

**Build, in this order:**
1. **Ingestion pipeline (6h):** parse with Docling or Unstructured (PDF tables, headings), normalize, dedupe (content hash), store document metadata. Use a **bounded queue + worker pool** so ingestion applies backpressure instead of falling over.
2. **Chunking experiments (3h):** fixed-size, recursive, heading-aware/semantic, parent–child. Measure each one; don't guess.
3. **Embeddings (3h):** local model vs. one API model; batching; store the embedding model version per chunk; a **re-embedding migration** when the model changes.
4. **Indexing (3h):** pgvector HNSW (tune `m`, `ef_search`), Postgres full-text/BM25, metadata filters, **ACL filter applied at query time** (users never retrieve chunks they can't see).
5. **Retrieval quality (6h):** hybrid search + **Reciprocal Rank Fusion**, **cross-encoder reranking**, **contextual retrieval** (an LLM-written context prefix per chunk), query rewriting / multi-query / HyDE.
6. **Agentic RAG (5h):** LangGraph corrective/self-RAG: route → retrieve → grade relevance → rewrite or web-fallback → generate with citations → check groundedness. Add a "can't answer" path.
7. **Freshness (2h):** incremental re-index on document change; deletes propagate to vectors (needed later for privacy).
8. **RAG evals (4h):** a 50-question golden set with gold chunk IDs. Retrieval: recall@k, MRR, nDCG. Generation: faithfulness, answer relevance, citation correctness (Ragas or your own LLM judge, calibrated against your labels in Phase 9).

**Optional (only if ahead):** GraphRAG/LightRAG on a subset; ColPali-style visual retrieval for scanned PDFs.

**Definition of done:** `make eval-rag` prints a table of chunking × retrieval strategy × recall@10 × faithfulness, and the final config beats naive vector search by a margin you measure. An ACL test proves user B can't retrieve user A's documents.

---

### Phase 4 — Tools & protocols: MCP, A2A, Agent Skills (15h)
1. **MCP server (6h):** expose Product A's search as an MCP server (Python MCP SDK / FastMCP) with tools, resources and prompts. Use streamable HTTP transport. Add **OAuth 2.1 authorization** against Keycloak, and scope tools per user.
2. **MCP client (3h):** your Pydantic AI and LangGraph agents consume both your server and one third-party MCP server (e.g. GitHub or filesystem). **Pin a hash of each tool descriptor**; if the hash changes, require re-approval (from v1's Tier-2 chaos list).
3. **A2A (3h):** publish an Agent Card for the Knowledge Agent. A second agent (the Factory's "requirements analyst") discovers it and delegates questions over A2A.
4. **Agent Skills (3h):** package one capability (e.g. "write a release note in house style") as a skill folder, loaded on demand by the Claude Agent SDK harness or your own.

**Read:** the MCP spec (authorization and security sections), the A2A spec overview, OWASP MCP Top 10 (from v1).

**Definition of done:** `make test-p4`. An unauthenticated MCP call is rejected, a scoped user only sees allowed tools, and a changed tool descriptor triggers re-approval.

---

### Phase 5 — Production backend: auth, tenancy, backpressure, gateway (30h)
**AuthN/AuthZ (8h)**
- Keycloak realm with 2 tenants, users and roles. FastAPI validates JWTs (JWKS, audience, expiry).
- RBAC (`viewer`/`editor`/`admin`) plus **Postgres Row-Level Security** keyed on `tenant_id`, so a bug in app code still can't leak across tenants.
- Service-to-service auth (client credentials) for workers. Secrets come from env/sops, never the repo.
- **Agent identity:** the agent acts *on behalf of* a user with that user's scopes (token exchange / downscoped tokens), not as a superuser.

**Backpressure and resilience (10h)**
- Inbound: per-tenant rate limits (Redis), **bounded job queue**; when full return **429/503 + `Retry-After`** (load shedding) instead of queueing forever.
- Admission control based on queue depth and LLM gateway headroom.
- Outbound: v1's **dual RPM/TPM token bucket with reserve-then-refund**, honoring provider `retry-after`, with jitter and capped retries. **Circuit breaker** per provider with fallback (local model or a second provider).
- Streaming responses (SSE) with client-disconnect cancellation, so you stop paying for tokens nobody reads.
- Timeouts at every hop; deadline propagation.

**LLM gateway (6h)**
- Move routing into LiteLLM: model aliases, fallbacks, per-tenant budgets/keys, response caching. Add a **semantic cache** (Redis + embeddings) with a similarity threshold you've tested.
- Cost-per-request attribution in traces (tokens, cached tokens, $, tenant).

**Reliability patterns (6h)**
- Transactional outbox + idempotency keys on all write APIs (from v1).
- **Load test with k6 or Locust:** ramp to 5× capacity.

**Definition of done:** `make load` shows p95 latency staying bounded while excess requests get fast 429s (not timeouts), and other tenants are unaffected when one tenant floods. `make test-tenancy` proves RLS blocks a deliberately buggy query.

---

### Phase 6 — Durable execution with Temporal (22h, trimmed from v1)
Keep v1 Block D almost as-is, plus the LangGraph contrast:
1. Wrap Product A's long ingestion job and Product B's job in Temporal workflows. Pydantic AI uses its Temporal integration.
2. Idempotency keys on every side-effecting activity. Human approval via a **signal** that survives restarts.
3. Workflow **versioning**: deploy changed code while an old run is mid-flight.
4. **Kill tests:** SIGKILL the worker at random step boundaries; stop the whole compose stack and restart it. Both must finish with zero duplicate side effects.
5. **Comparison note (2h):** LangGraph checkpointer vs. Temporal event history: what survives a mid-node kill. Mention Restate/DBOS/Inngest as alternatives, one paragraph each.

**Definition of done:** `make chaos-durable` passes 20 randomized kill runs in a row.

---

### Phase 7 — Multi-agent, swarms & the software factory (32h) → Product B
**Patterns spike (8h):** implement each one on the same task, then measure tokens, latency and quality:
- Supervisor / orchestrator-worker (LangGraph supervisor)
- **Swarm / handoffs** (LangGraph swarm or OpenAI Agents SDK handoffs): agents pass control based on specialty
- Critic / reviewer loop, and debate (2 proposers + judge)
- Parallel fan-out + reduce (map-reduce over files/docs)

Write down *when multi-agent loses*. Anthropic's write-up reports roughly 15× tokens vs. chat; check that against your own numbers.

**Software factory build (20h):**
```mermaid
flowchart LR
  I[Issue] --> S[Spec agent: acceptance criteria + tests-to-write]
  S --> H1{Human approves spec}
  H1 --> P[Planner: task DAG]
  P --> W1[Coder 1] & W2[Coder 2] & W3[Coder N]
  W1 & W2 & W3 --> V[Verification gate: tests fail-before / pass-after, lint, types, security scan]
  V -->|fail| P
  V --> R[Reviewer agent, read-only]
  R --> H2{Human approves PR}
  H2 --> PR[Open PR via idempotent activity]
```
- **Spec-driven development:** the spec and test list come first; coders implement against them.
- **Isolation:** each coder works in its own **git worktree + container sandbox** (no network, no credentials; v1's sandbox rules). Optional hosted sandbox: Modal, E2B or Daytona.
- **Workers can be your own harness *or* a headless coding CLI** (Claude Code / Codex / Gemini CLI in non-interactive mode). Compare the two.
- **Merge coordination:** detect conflicting edits between parallel coders; rebase or re-plan.
- **Least privilege per role:** spec and reviewer agents are read-only; only the final activity can push.
- Everything runs as a Temporal workflow from Phase 6, behind the gateway from Phase 5.

**Benchmark (4h):** 20 small issues on a toy repo with hidden tests. Compare single agent vs. factory on pass rate, $/issue and wall-clock time.

> [!NOTE]
> Local 8B models are too weak for real coding agents. Use `cloud/frontier` here with a hard per-run budget, and use local models only for cheap roles (classification, summarizing logs).

**Definition of done:** `make factory ISSUE=...` produces a verified PR on the toy repo, and the benchmark table is in `docs/`.

---

### Phase 8 — Security, privacy & guardrails (22h)
**Security (10h)** (v1 Block E, plus):
- `THREAT_MODEL.md` for both products: lethal-trifecta legs, trust boundaries, data flows (STRIDE).
- Architectural defenses: dual-LLM / quarantined-LLM pattern, plan-then-execute with locked tool lists, egress allow-lists, no secrets in sandboxes.
- Injection test set: poisoned docs in the RAG corpus, poisoned issues/READMEs, malicious MCP tool output.
- Automated red-teaming with **promptfoo** red-team and/or **garak**.

**Privacy and data governance (8h)**
- **PII detection/redaction with Presidio** at 3 points: before text goes to a cloud LLM, before logs/traces, and before embedding (configurable per tenant).
- Reversible pseudonymization for cases where the answer needs the real value.
- Data residency switch: tenant flag `local_only=true` forces local-model routing in LiteLLM.
- Retention policies; **right-to-delete** removes a user's data from Postgres, vectors, caches *and* traces.
- An audit log of every tool call and data access (who, on-behalf-of whom, what, when).

**Guardrails (4h):** input/output rails (e.g. Llama Guard-class local classifier, or NeMo Guardrails / Guardrails AI), schema validation on all tool args, topic restrictions for Product A.

**Definition of done:** `make test-security` passes the injection suite through architecture, not filters. `make test-privacy` seeds PII and asserts it never shows up in cloud requests, traces or logs, and that delete removes it everywhere.

---

### Phase 9 — Evals & LLMOps (22h)
(v1 Block E evals, expanded)
1. **Error analysis first:** read 50+ traces, write a failure taxonomy (Hamel Husain & Shreya Shankar's method).
2. **Golden sets:** RAG (from Phase 3), triage (Phase 2), factory benchmark (Phase 7). Deterministic graders wherever possible.
3. **LLM-as-judge done right:** binary pass/fail judges, calibrated against your own labels (report true-positive/true-negative rates), versioned judge prompts.
4. **Metrics:** pass@k *and* pass^k, cost/task, p95 latency, cache hit rate.
5. **CI gate:** GitHub Actions runs a fast eval subset on every PR. A regression blocks the merge. Full suite runs nightly.
6. **Online evals:** sample production traces → async judge → dashboard. User feedback capture.
7. **Change management:** prompt versioning, model-swap regression run, **shadow mode** (new version runs in parallel; its outputs are logged, not shown).
8. *Optional:* prompt optimization with DSPy.

**Definition of done:** a deliberately bad prompt change in a PR is blocked by CI with a readable diff of failing cases.

---

### Phase 10 — Deploy to production (28h)
1. **Containers (3h):** multi-stage images, non-root, SBOM + image scan (Trivy).
2. **Local Kubernetes (8h):** kind or k3d + **Helm chart** for API, workers, LiteLLM and Phoenix; managed-style Postgres via an operator (CloudNativePG) or external; ConfigMaps/Secrets; liveness/readiness probes; PodDisruptionBudgets.
3. **Autoscaling on queue depth (3h):** KEDA scales workers on Temporal task-queue or Redis backlog.
4. **IaC + one cloud (8h):** Terraform for one cloud (pick whichever your target companies use: GKE/Cloud Run or EKS/ECS). Managed Postgres with pgvector, secret manager, private networking. **Tear it down after the demo** to control cost.
5. **CI/CD (3h):** GitHub Actions: lint → unit → eval gate → build → deploy to staging → smoke → manual promote → **canary** (e.g. 10% → 100%), automatic rollback on SLO burn.
6. **Operate (3h):** SLOs (availability, p95 latency, task success rate, $/task), alerts, a dashboard, and 3 runbooks (provider outage, cost spike, injection incident).

**Note on model serving:** vLLM/TGI need a GPU, so they won't run on your Mac. Read how they work (continuous batching, KV cache, quantization). Optionally rent a GPU for 2 hours to serve an open model behind LiteLLM.

**Definition of done:** `make deploy-local` brings up the full system on kind. One cloud deploy runs the full pipeline with a canary and a forced rollback demo, recorded.

---

### Phase 11 — FDE capstone simulation (20h)
Act out a real engagement with a fictional customer, e.g. *"Acme Insurance wants claims adjusters to query policy docs and auto-draft claim summaries."*
1. **Discovery (3h):** stakeholder map, current workflow, success metrics (e.g. "time-to-answer −50%, ≥90% citation accuracy"), data inventory, compliance constraints. Write a 2-page **solution brief**.
2. **Integration (6h):** connect 2 "customer" systems via MCP (e.g. Google Drive/SharePoint-like doc store + a ticketing system), plus SSO through their IdP (simulate with a second Keycloak realm).
3. **POC in a "customer VPC" (5h):** deploy Product A into a separate k8s namespace/cluster with *only config changes* (tenant config, data residency = `local_only`). Shadow mode for one "week" of replayed queries.
4. **Readout (3h):** an eval report in business terms, risks and mitigations, cost per query at projected volume, rollout plan. Make a 10-slide exec deck and a 5-minute demo video.
5. **Interview prep (3h):** practice 5 agentic system-design prompts out loud using your own system: "design a support agent for 10k tenants", "make an agent safe with email access", "cut LLM cost 60%", "RAG answers are wrong, debug it", "roll out a new model safely".

**Deliverables:** solution brief, deployment guide, eval report, deck, demo video.

---

### Final portfolio (what you'll be able to show)
- `agent-platform` public repo: `make up` runs locally; Helm + Terraform included.
- Docs: architecture diagram, ADRs, `framework-matrix.md`, `THREAT_MODEL.md`, durability comparison, RAG experiment table, factory benchmark, chaos report, SLOs and runbooks.
- Demo videos: Knowledge Agent (with ACL + PII) and Software Factory (parallel agents → PR).
- FDE case study package.

### If you fall behind (cut in this order)
1. Optional items (GraphRAG, ColPali, DSPy, GPU serving, CrewAI/AutoGen)
2. A2A and Agent Skills (keep MCP)
3. Cloud deploy (keep local k8s + CI/CD)
4. Swarm pattern spikes beyond supervisor + handoff
5. Shrink benchmarks (50 → 25 RAG questions; 20 → 10 issues)

**Never cut:** the local always-runnable rule, tracing, auth + RLS tenant isolation, backpressure load test, kill test + idempotency, PII test, threat model, CI eval gate.

### Cost control
- `local/*` models by default; `cloud/*` only for coding agents, judge calibration and final benchmarks.
- LiteLLM per-key budgets act as a hard stop. A per-run $ cap in code is the second layer.
- Cloud infrastructure only during Phase 10/11 demos, then `terraform destroy`.

### Caveats
- Hours and dollars are estimates. Re-plan at the end of Phases 3, 6 and 9.
- This field moves fast. Library names and APIs above were current as of my knowledge; check each project's current docs (especially LangChain/LangGraph APIs, MCP auth spec revisions, and which Ollama models support tool calling) before each phase.
- v1 resources (Decoding AI course, Anthropic engineering posts, Hamel's evals material, Simon Willison's security posts, OWASP lists) still apply and are referenced where they fit.
