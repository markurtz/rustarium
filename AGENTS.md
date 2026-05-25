# AGENTS.md — AI Agent & Coding Assistant Guide

> **This file provides repository-specific instructions to AI coding agents** (e.g., OpenAI Codex, GitHub Copilot, Gemini, Claude, Cursor).
> Human contributors should refer to [DEVELOPING.md](DEVELOPING.md).

## Project Context

**`rustarium`** A high-performance, telemetrized process orchestrator and sandbox for Python and WASM, forged in Rust.
**Primary language:** `Python 3.10+`\
**Package manager:** `Hatch`

## Critical Constraints

> [!CAUTION]
> 1. **Never commit secrets.** Do not add API keys, tokens, or credentials anywhere.
> 1. **Do not modify `LICENSE` or `NOTICE`.** These are legally binding.
> 1. **Do not modify workflow trigger conditions** without human review.
> 1. **All new source files must include the Apache 2.0 copyright header.**
> 1. **Use `{{double_braces}}` for template placeholders.** Never hard-code them.

## Repository Layout

- `.github/workflows/`: CI/CD pipelines. Files prefixed with `_` are reusable templates.
- `docs/`: Zensical documentation source.
- `src/`: Primary application source code.
- `tests/`: Organized into `python/unit/`, `python/integration/`, and `e2e/`.

## Executable Commands

- **Formatting:** `hatch run all:format` (or `hatch run python:format`, `hatch run rust:format`, `hatch run project:format`, `hatch run oci:format`)
- **Linting:** `hatch run all:lint` (cascades to all environments) or individual checks (e.g., `hatch run python:lint`, `hatch run project:lint`)
- **Type Checking:** `hatch run all:types` (cascades to python/rust check targets) or environment-specific
- **Testing:** `hatch run all:tests` (runs python + rust unit/integration and project e2e), `hatch run python:tests` (with optional `-cov` suffix)
- **Security Audits:** `hatch run all:security` or environment-specific (e.g., `hatch run python:security`)
- **Docs:** `hatch run project:docs-serve` (local dev server) / `hatch run project:docs` (static build using Zensical)
- **Build:** `hatch build` (Maturin Python package build) or `hatch run all:build` (builds python, OCI, docs)

## Code Style & Patterns

- **No magic strings or numbers** — define constants.
- **Prefer explicit over implicit.**
- **One responsibility per module.**
- Every public function, class, and module must have a docstring.
- Follow [Conventional Commits](https://www.conventionalcommits.org/).

## GitHub Actions Workflows

- **Reusable Templates (`_*.yml`):** Never trigger directly. Ensure changes are backward-compatible.
- **Lifecycle:**
  - `development.yml`: PR open/sync (unit + smoke)
  - `main.yml`: Push to `main` (unit + integration + sanity)
  - `nightly.yml`, `weekly.yml`, `release.yml`: Standard scheduled/release flows.

## Documentation

- **`docs/`** and **`zensical.toml`** control the site.
- Use `{{placeholder}}` variables for templated fields (e.g., `rustarium`, `markurtz`).

## Agent Notes

_Add notes here when updating instructions for AI agents._
