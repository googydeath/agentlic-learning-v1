.PHONY: help setup up down ps logs smoke smoke-free mcp lint test check-all \
        lock-checks unlock-checks verify-checks \
        check-p0 check-p1 check-p2 check-p3 check-p4 check-p5 check-p6 check-p7 \
        check-p8 check-p9 check-p10 check-p11 check-p12 check-p13 check-p14 check-p15 \
        test-p1 test-p2 eval-rag test-p4 test-p5 load test-tenancy chaos-durable \
        test-p8 factory test-p10 test-security test-privacy eval-ci test-p13 deploy-local test-p15

CONTAINER_RUNTIME ?= docker
COMPOSE ?= $(CONTAINER_RUNTIME) compose
PROFILE ?= core
ISSUE ?= 1
GEN_MODEL ?= local/chat

help:
	@echo "Agent Platform (v3 — Zero-Cost, Agent-Driven)"
	@echo ""
	@echo "Core lifecycle (supports CONTAINER_RUNTIME=docker or podman):"
	@echo "  make setup            Install Python 3.12 env via uv and copy .env"
	@echo "  make up               Start container stack (PROFILE=core|auth|durable|privacy|all)"
	@echo "  make down             Stop container stack"
	@echo "  make smoke            Offline smoke test (Ollama -> LiteLLM -> pgvector -> Phoenix)"
	@echo "  make smoke-free       Probe configured free cloud LLM tiers"
	@echo "  make mcp              Run the starter Agent Platform MCP server (stdio)"
	@echo ""
	@echo "Code-generation workflow (you don't hand-write code):"
	@echo "  make gen-pN           Auto-generate Phase N code via LiteLLM (GEN_MODEL=local/chat|free/smart)"
	@echo "  make prompt-pN        Print the ready-to-paste agent prompt for Phase N (0..15)"
	@echo "  make check-pN         Run the automated checker for Phase N (0..15)"
	@echo "  make check-all        Run checkers for all 16 phases and print a status table"
	@echo ""
	@echo "Phase proof targets:"
	@echo "  make test-p1 | test-p2 | eval-rag | test-p4 | test-p5 | load | test-tenancy"
	@echo "  make chaos-durable | test-p8 | factory ISSUE=1 | test-p10 | test-security"
	@echo "  make test-privacy | eval-ci | test-p13 | deploy-local | test-p15"

setup:
	@test -f .env || cp .env.example .env
	uv sync --python 3.12

up:
	@test -f .env || cp .env.example .env
	$(COMPOSE) --profile $(PROFILE) up -d

down:
	$(COMPOSE) --profile all down

ps:
	$(COMPOSE) --profile all ps

logs:
	$(COMPOSE) --profile $(PROFILE) logs -f --tail=100

smoke:
	uv run python scripts/smoke.py

smoke-free:
	uv run python scripts/smoke_free.py

mcp:
	uv run python -m agent_platform.mcp_server

lint:
	uv run ruff check src scripts checks tests

test:
	uv run pytest tests

lock-checks:
	shasum -a 256 checks/run_check.py > checks/.checksums.sha256
	chmod a-w checks/run_check.py checks/.checksums.sha256
	@echo "Locked checks/ read-only and recorded SHA-256."

unlock-checks:
	chmod u+w checks/run_check.py checks/.checksums.sha256

verify-checks:
	shasum -a 256 -c checks/.checksums.sha256

# Automated code generator: make gen-p0 .. make gen-p15
gen-p0 gen-p1 gen-p2 gen-p3 gen-p4 gen-p5 gen-p6 gen-p7 gen-p8 gen-p9 gen-p10 gen-p11 gen-p12 gen-p13 gen-p14 gen-p15:
	@uv run python scripts/gen_code.py $(patsubst gen-p%,%,$@) --model $(GEN_MODEL)

# Code-generation prompt printer: make prompt-p0 .. make prompt-p15
prompt-p0 prompt-p1 prompt-p2 prompt-p3 prompt-p4 prompt-p5 prompt-p6 prompt-p7 prompt-p8 prompt-p9 prompt-p10 prompt-p11 prompt-p12 prompt-p13 prompt-p14 prompt-p15:
	@uv run python scripts/gen_prompt.py $(patsubst prompt-p%,%,$@)

# Automated phase checkers: make check-p0 .. make check-p15
check-p0 check-p1 check-p2 check-p3 check-p4 check-p5 check-p6 check-p7 check-p8 check-p9 check-p10 check-p11 check-p12 check-p13 check-p14 check-p15:
	@uv run python checks/run_check.py $(patsubst check-p%,%,$@)

check-all:
	@uv run python checks/run_check.py all

# Phase-specific proof targets (wired to checks/run_check.py until generated)
test-p1:       ; @$(MAKE) check-p1
test-p2:       ; @$(MAKE) check-p2
eval-rag:      ; @$(MAKE) check-p3
test-p4:       ; @$(MAKE) check-p4
test-p5:       ; @$(MAKE) check-p5
load:          ; @$(MAKE) check-p6
test-tenancy:  ; @$(MAKE) check-p6
chaos-durable: ; @$(MAKE) check-p7
test-p8:       ; @$(MAKE) check-p8
factory:       ; @echo "Running factory check for ISSUE=$(ISSUE)" && $(MAKE) check-p9
test-p10:      ; @$(MAKE) check-p10
test-security: ; @$(MAKE) check-p11
test-privacy:  ; @$(MAKE) check-p11
eval-ci:       ; @$(MAKE) check-p12
test-p13:      ; @$(MAKE) check-p13
deploy-local:  ; @$(MAKE) check-p14
test-p15:      ; @$(MAKE) check-p15
