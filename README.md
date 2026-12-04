# Mule + MCP Enterprise AI Use Cases

A practical, vendor-neutral collection of enterprise integration patterns combining MuleSoft APIs with AI assistants and the Model Context Protocol (MCP).

**Repository:** [expertsekhar/MCP](https://github.com/expertsekhar/MCP)

## What this collection demonstrates

- Exposing governed enterprise capabilities through API-led connectivity
- Designing read-only MCP tools over enterprise System, Process and Experience APIs
- Connecting AI assistants to CRM, finance, procurement, manufacturing, ITSM, knowledge and governance domains
- Applying security, authorization, auditability, data minimization and human approval boundaries
- Building testable reference services with synthetic data

## Use-case catalogue and delivery status

| Use case | Theme | Pull request / status |
|---|---|---|
| 01 | AI Customer Support Agent | Repository PR not confirmed in current PR inventory |
| 02 | AI Sales Assistant | Repository PR not confirmed in current PR inventory |
| 03 | Intelligent Lead Qualification | Repository PR not confirmed in current PR inventory |
| 04 | AI Order Management Assistant | Repository PR not confirmed in current PR inventory |
| 05 | AI Supply Chain Visibility | Repository PR not confirmed in current PR inventory |
| 06 | AI Customer 360 Insights | [PR #1 — merged](https://github.com/expertsekhar/MCP/pull/1) |
| 07 | AI Billing Assistant | [PR #2 — merged](https://github.com/expertsekhar/MCP/pull/2) |
| 08 | AI Procurement Assistant | [PR #3 — open](https://github.com/expertsekhar/MCP/pull/3) |
| 09 | AI Finance Assistant | [PR #4 — open](https://github.com/expertsekhar/MCP/pull/4) |
| 10 | AI Contract Intelligence Assistant | [PR #5 — open](https://github.com/expertsekhar/MCP/pull/5) |
| 11 | AI Manufacturing Operations Assistant | [PR #6 — open](https://github.com/expertsekhar/MCP/pull/6) |
| 12 | AI HR & Workforce Assistant | [PR #7 — open](https://github.com/expertsekhar/MCP/pull/7) |
| 13 | AI Finance & Treasury Co-Pilot | [PR #8 — open](https://github.com/expertsekhar/MCP/pull/8) |
| 14 | AI IT Service Management Assistant | [PR #9 — open](https://github.com/expertsekhar/MCP/pull/9) |
| 15 | AI Sales & Revenue Forecasting Assistant | [PR #10 — open](https://github.com/expertsekhar/MCP/pull/10) |
| 16 | AI Customer Experience & Sentiment Intelligence | [PR #11 — open](https://github.com/expertsekhar/MCP/pull/11) |
| 17 | AI Enterprise Knowledge Management Assistant | [PR #12 — open](https://github.com/expertsekhar/MCP/pull/12) |
| 18 | AI Enterprise Risk & Compliance Assistant | [PR #13 — open](https://github.com/expertsekhar/MCP/pull/13) |
| 19 | AI Enterprise Project & Portfolio Management Assistant | [PR #14 — open](https://github.com/expertsekhar/MCP/pull/14) |
| 20 | AI Enterprise Sales & Marketing Intelligence Assistant | [PR #15 — open](https://github.com/expertsekhar/MCP/pull/15) |

PR status was checked when this index was prepared. Open means proposed and not yet part of `main`. The first five use cases have prior working-package history, but their current repository paths/PRs were not confirmed during this inventory; they are deliberately not represented as merged.

## Standard example structure

Each submitted use case is intended to include:
- `README.md` — scope, setup, endpoints, tools and limitations
- `backend/` — FastAPI mock service
- `data/` — synthetic fixtures
- `mcp_server/` — transport-neutral tool facade
- `mule/` — illustrative MuleSoft API scaffold
- `tests/` — automated tests and optional API probe
- `docs/` — architecture, security and implementation guidance
- A root GitHub Actions workflow scoped to the example

Directory paths for individual use cases are under `mule-mcp-ai-usecases-repo/examples/`.

## Getting started

Choose a use case directory and follow its README. Most recent examples use Python 3.11+ and FastAPI. Install that example's `requirements.txt`, start its mock API with Uvicorn and run its pytest suite.

## Architecture and release guidance

- [Master architecture](docs/master-architecture.md)
- [Validation and release checklist](docs/validation-and-release.md)
- [Delivery status](docs/release-status.md)

## Important implementation boundary

The examples are reference implementations, not a claim of production connectivity. A transport-neutral MCP facade is not itself a deployed MCP server. Mule XML/POM scaffolds require validation in the target Anypoint Studio/Mule runtime. Synthetic test success does not establish live integration, security certification or production readiness.

Use synthetic data only. Apply authorization before retrieval, preserve source-system lineage, log tool access, and require human approval for consequential write operations.
