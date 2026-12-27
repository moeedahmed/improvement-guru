# Product Direction & Technical Constraints

This document captures durable product scope and safety invariants for `improvement-guru`.

## Scope & Product Boundary

- **Core product (`v0.1.0`, MIT):** Local-first, stdlib-only Python toolkit for healthcare quality improvement (QI) and clinical audit workflows — structured project scaffolding by region/source profile, assistive de-identification scanning of tabular exports, and deterministic run-chart signal analysis.
- **QI Project Workflow Evolution:** Next development slices evolve the toolkit from static scaffolding/charts into a deterministic local project-state and QI-method workflow engine (structured project record, next-step guidance, explicit run-chart rule enforcement, and data-safety gates) while keeping zero patient-identifiable data and zero runtime telemetry.
- **Separation from Teaching:** Structured weekly QI educational curricula sit outside this repository; this repository owns the software toolkit and static skill guides.

## Analytical & Safety Guarantees

- **Run-chart rules must be named and explicit:** Shift signals (`>= 6` consecutive points on one side of the median) and related chart rules are stated explicitly alongside outputs so clinicians can audit every chart directly.
- **De-identification boundaries (`SAFETY.md`):**
  - The de-id scanner normalises non-ASCII digits onto an ASCII copy before matching NHS numbers, phone numbers, and dates, and bounds DOB-like date checks cleanly (`1900-01-01` through current date).
  - The scanner remains assistive pattern-matching only (UK-focused patterns by default) — never claim reliable anonymisation or suitability for real patient-identifiable data.
  - Not clinical decision support and never implies local governance approval.

## Repository Hygiene & Release Gates

- Public repository with strict `main` branch protection and required OS x Python CI checks.
- Run `./scripts/verify_changed.sh` after every change and `./scripts/verify_release.sh` before tagging a release (`docs/RELEASE_PROCESS.md`).
- Keep third-party source links current (`python3 scripts/check_sources.py`; `--dry-run` only lists the URLs) and maintain an explicit security contact and release notes before PyPI publication.
