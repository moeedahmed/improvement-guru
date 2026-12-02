# What Good Looks Like — Improvement Guru

## 1. Who it is for and the one job it does
Improvement Guru is for doctors and quality improvement (QI) teams starting a clinical audit or QI project via a local CLI or agent skill. Its one job is to offer a free, MIT-licensed, local-first toolkit that scaffolds source-grounded QI projects, annotates synthetic or de-identified run charts and scans for common identifier patterns without accounts or telemetry.

## 2. What good looks like
1. Installing from a pinned Git tag (`v0.1.0`+) works in a fresh Python 3.11+ venv on macOS, Linux and Windows.
2. `improvement-guru new <name> --profile <country>` atomically creates nine files with valid source maps across all five profiles (global, UK, US, Canada, Australia).
3. `improvement-guru charts run-chart` marks median, shift and trend signals accurately on synthetic or de-identified CSVs and rejects malformed input cleanly.
4. `improvement-guru deid scan` and `deid redact` flag supported patterns and write separate copies without editing inputs, warning they are assistive only.
5. Installed CLI runs offline with zero accounts, telemetry, AI calls or network traffic.
6. Guides and examples use synthetic-only fixtures (NHS 999 test numbers) and cite primary QI authorities (target zero cross-OS CI regressions, proposed).

## 3. How we measure it and today's known status
- **Checks:** `./scripts/verify_changed.sh` (`pytest`, `compileall`, `scripts/release_check.py`), `./scripts/verify_release.sh` (`--install-smoke`, source checks), `.github/workflows/ci.yml` (12-job OS/Python matrix), and `security.yml` (gitleaks, `bandit`, `pip-audit`).
- **Known status (2 Dec 2026):** Public MIT `v0.1.0` is live, the freeze lifted fully on 26 Nov, and CI plus security scans pass on `main`. Open PRs draft a ChatGPT directory package (PR #21) and project-record tracking (PR #16). Usage is unverified.

## 4. Safety lines that always apply
- No patient-identifiable details; synthetic or fully de-identified data only, and `deid` is never called reliable de-identification or an IG tool of record.
- Public agents never connect to personal memory (GBrain or Hindsight).
- Beta and waitlist data reported as counts only.
- Payments and paid tiers stay off until further notice.
- Clinical and QI method content is checked by reviewers against primary standards.

## 5. Out of scope
Hosted dashboards, full SPC parity, clinical decision support, governance/Caldicott approval, and real patient records.

## 6. Open questions for Moeed
1. Should the ChatGPT directory package (PR #21) submit first, or wait for PR #16?
2. Stay Git-tag install only for now, or plan a PyPI release?
