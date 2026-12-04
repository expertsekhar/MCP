# Mule + MCP Enterprise AI Use Cases

A practical, vendor-neutral collection of enterprise integration patterns combining MuleSoft APIs with AI assistants and the Model Context Protocol (MCP).

**Repository:** [expertsekhar/MCP](https://github.com/expertsekhar/MCP)

## What this collection demonstrates

- Exposing governed enterprise capabilities through API-led connectivity
- Designing read-only MCP tools over enterprise System, Process and Experience APIs
- Connecting AI assistants to CRM, finance, procurement, manufacturing, ITSM, knowledge and governance domains
- Applying security, authorization, auditability, data minimization and human approval boundaries
- Building testable reference services with synthetic data

## Use-case catalogue

All listed repository pull requests have been merged into `main`.

| Use case | Theme | Repository status |
|---|---|---|
| 01 | AI Customer Support Agent | Prior package exists; repository path not confirmed |
| 02 | AI Sales Assistant | Prior package exists; repository path not confirmed |
| 03 | Intelligent Lead Qualification | Prior package exists; repository path not confirmed |
| 04 | AI Order Management Assistant | Prior package exists; repository path not confirmed |
| 05 | AI Supply Chain Visibility | Prior package exists; repository path not confirmed |
| 06 | AI Customer 360 Insights | [PR #1 — merged](https://github.com/expertsekhar/MCP/pull/1) |
| 07 | AI Billing Assistant | [PR #2 — merged](https://github.com/expertsekhar/MCP/pull/2) |
| 08 | AI Procurement Assistant | [PR #3 — merged](https://github.com/expertsekhar/MCP/pull/3) |
| 09 | AI Finance Assistant | [PR #4 — merged](https://github.com/expertsekhar/MCP/pull/4) |
| 10 | AI Contract Intelligence Assistant | [PR #5 — merged](https://github.com/expertsekhar/MCP/pull/5) |
| 11 | AI Manufacturing Operations Assistant | [PR #6 — merged](https://github.com/expertsekhar/MCP/pull/6) |
| 12 | AI HR & Workforce Assistant | [PR #7 — merged](https://github.com/expertsekhar/MCP/pull/7) |
| 13 | AI Finance & Treasury Co-Pilot | [PR #8 — merged](https://github.com/expertsekhar/MCP/pull/8) |
| 14 | AI IT Service Management Assistant | [PR #9 — merged](https://github.com/expertsekhar/MCP/pull/9) |
| 15 | AI Sales & Revenue Forecasting Assistant | [PR #10 — merged](https://github.com/expertsekhar/MCP/pull/10) |
| 16 | AI Customer Experience & Sentiment Intelligence | [PR #11 — merged](https://github.com/expertsekhar/MCP/pull/11) |
| 17 | AI Enterprise Knowledge Management Assistant | [PR #12 — merged](https://github.com/expertsekhar/MCP/pull/12) |
| 18 | AI Enterprise Risk & Compliance Assistant | [PR #13 — merged](https://github.com/expertsekhar/MCP/pull/13) |
| 19 | AI Enterprise Project & Portfolio Management Assistant | [PR #14 — merged](https://github.com/expertsekhar/MCP/pull/14) |
| 20 | AI Enterprise Sales & Marketing Intelligence Assistant | [PR #15 — merged](https://github.com/expertsekhar/MCP/pull/15) |

Use Cases 01–05 have earlier working-package history, but their repository paths and source artifacts have not yet been confirmed. The current repository catalogue therefore distinguishes the 15 merged repository examples (06–20) from those earlier packages.

## Standard example structure

Examples are intended to include:
- `README.md` — scope, setup, endpoints, tools and limitations
- `backend/` — FastAPI mock service
- `data/` — synthetic fixtures
- `mcp_server/` — transport-neutral tool facade
- `mule/` — illustrative MuleSoft API scaffold
- `tests/` — automated tests and optional API probe
- `docs/` — architecture, security and implementation guidance
- A root GitHub Actions workflow scoped to the example

Directory paths for repository examples are under `mule-mcp-ai-usecases-repo/examples/`.

## Getting started

Choose an example directory and follow its README. Check its declared Python version and dependencies, install its `requirements.txt`, start its mock API with Uvicorn and run its pytest suite.

## Architecture and release guidance

- [Master architecture](docs/master-architecture.md)
- [Validation and release checklist](docs/validation-and-release.md)
- [Delivery and validation status](docs/release-status.md)

## Important implementation boundary

These examples are reference implementations, not a claim of production connectivity. A transport-neutral MCP facade is not itself a deployed MCP server. Mule XML/POM scaffolds require validation in the target Anypoint Studio/Mule runtime. Passing Python tests validates the mock application only; it does not establish live integration, security certification or production readiness.

Use synthetic data only. Apply authorization before retrieval, preserve source-system lineage, log tool access, and require human approval for consequential write operations.
