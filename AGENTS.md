# AGENTS.md — Improvement Guru

## 1. What this product is and who it's for
Agent-native, local-first healthcare quality-improvement (QI) and clinical audit toolkit for doctors and clinical teams. Ships as a pure Python library and `improvement-guru` CLI (`improvement_guru/`) with project scaffolding by source-region profile, deterministic PII scan/redaction on CSV exports, statistical run-chart analysis, and static agent skill guides. No database, web server, or bot.

## 2. How to run, test and release
- Local tests are the proof; GitHub Actions stays off the paid path (for this public repository, free GitHub Actions CI also runs the 12-job matrix on every push and PR and must pass before merge).
- Change gate: `./scripts/verify_changed.sh` (`python3 -m pytest -q`, `python3 -m compileall improvement_guru tests scripts`, `python3 scripts/release_check.py`).
- Release gate (before tags/releases): `./scripts/verify_release.sh` (adds `release_check.py --install-smoke` and `check_sources.py --dry-run`).
- Release process: route every change through a branch and PR (`docs/RELEASE_PROCESS.md`); tags and public announcements require Moeed's explicit approval.

## 3. Rules it must follow
- No patient-identifiable data anywhere in the repository, fixtures, or logs (synthetic data only, using the NHS England `999` test-range convention for NHS numbers).
- Payments and pricing stay off until written immigration advice confirms the boundary.
- Public agents never connect to GBrain, Hindsight, Bitwarden, or private rules.
- Beta and waitlist data are counts only and are never stated publicly.
- Never commit secrets or credentials; never describe Moeed publicly as founder, CEO, owner, entrepreneur, or maker.
- Never remove `SAFETY.md` boundaries when editing skill guides or docs; the de-id scanner is assistive pattern-matching, not proof of anonymisation or clinical decision support.
- No `CLAUDE.md`, `.claude/CLAUDE.md`, or `CLAUDE.local.md` in this repository (`AGENTS.md` is the sole agent notes file).

## 4. Where things live
- **Agent notes:** this `AGENTS.md` (`CLAUDE.md` removed; Claude Code v2.1.277+, Codex, Cursor, and Antigravity read `AGENTS.md` natively).
- **To-do list:** this repo's GitHub Issues and the Guru products board (`https://github.com/users/moeedahmed/projects/2`).
- **Big picture:** GBrain `20-wiki/areas/products`.
- **Product, threat model, verify:** [docs/PRODUCT.md](docs/PRODUCT.md), [docs/SECURITY.md](docs/SECURITY.md), [verify skill](.claude/skills/verify/SKILL.md) (run before calling a change done, and as the local merge gate).
- **Key repo files:** `improvement_guru/{charts,deid,scaffold,sources,paths}.py`, `improvement_guru/cli.py`, `SAFETY.md`, `WHAT-GOOD-LOOKS-LIKE.md`, `docs/ARCHITECTURE.md`, `docs/AGENT_INTERFACE.md`, `docs/RELEASE_PROCESS.md`, `docs/RELEASE_READINESS.md`, `docs/rollback.md`, `scripts/verify_changed.sh`, `scripts/verify_release.sh`.

## 5. Dated decisions log
- **2026-12-10:** `AGENTS.md` is the single notes file in this repository and `CLAUDE.md` has been removed, because Claude Code v2.1.277+, Codex, Cursor, and Antigravity all read `AGENTS.md` natively when no `CLAUDE.md`, `.claude/CLAUDE.md`, or `CLAUDE.local.md` exists; every Mac session checks at close that `AGENTS.md` is still current (Moeed, 10 Dec 2026 01:51 & 02:00 UK).
- **2026-10-01:** Public releases, published tags, and announcements require Moeed's explicit yes and green 12-job PR CI (`docs/RELEASE_PROCESS.md`).

## 6. End-of-session check
At the end of every Mac session:
1. Check that `AGENTS.md` is still current.
2. Add any new durable decision (with date) to section 5 and update any changed section above.
3. Update the owning GitHub issue and its status on the Guru products board (`https://github.com/users/moeedahmed/projects/2`).

---

## Stack

- Python 3.11–3.14, `setuptools`/`pyproject.toml` packaging
- `improvement_guru/{charts,deid,scaffold,sources,paths}.py` — engine modules
- `improvement_guru/cli.py` — CLI entry point (`improvement-guru` console script)
- `pytest` for unit tests (`tests/`)
- GitHub Actions CI: `.github/workflows/ci.yml`, matrix across ubuntu/macos/windows x Python 3.11–3.14

## Change safety gate

Do not claim a change is "done" or "release-ready" without a green run of the relevant gate below. State which one you ran and paste/summarise its output as proof.

- **Every change**: `./scripts/verify_changed.sh` — full pytest suite + `compileall` + `scripts/release_check.py` (in-process smoke: all 5 source profiles scaffold correctly, de-id scan/redact round-trips on the synthetic fixture, run-chart analysis produces shift signals on all 3 synthetic examples, skill-guide frontmatter/safety anchors intact). Fast, fully offline. Run before calling any change done.
- **Before release/tag**: `./scripts/verify_release.sh` — `verify_changed` plus `release_check.py --install-smoke` (installs into a fresh network-isolated venv and drives the packaged `improvement-guru` console commands end to end) and `check_sources.py --dry-run` (source-profile URL list integrity, no live requests). CI (`.github/workflows/ci.yml`) runs the equivalent steps on every push/PR. See `docs/rollback.md` for the rollback playbook.

No repo here owns a database or applies schema migrations, so there is no migration-safety policy — see `docs/rollback.md` for why.

## Safety boundaries

See `SAFETY.md`. The de-id scanner is assistive pattern-matching, not proof of anonymisation; this is not clinical decision support or an information-governance tool of record.

## Rules

- Complete code only, no placeholders or TODOs
- Commit messages: conventional commits (feat/fix/chore/docs)
- Never use real patient-identifiable data anywhere in this repo, including test fixtures — synthetic data only (NHS England `999` test-range convention for NHS numbers)
- Never remove the `SAFETY.md` boundaries when editing skill guides or docs
- Public releases, published tags and announcements need Moeed's explicit yes and go through a pull request (`docs/RELEASE_PROCESS.md`). This is stricter than the Release line in the product standard below, so it wins.

---

## Scope Guard

Complete the current task with the minimum sufficient change.

- Before editing, define the outcome, non-goals, expected files, and proof.
- Read the relevant code, tests, and configuration directly; resolve ambiguous or unverified premises first.
- Reuse existing helpers, patterns, and test setup. Fix the root cause rather than stacking workarounds.
- Add an abstraction only for an explicit requirement or a second real caller in the current task.
- Preserve behaviour outside the requested change and remove replaced code unless compatibility is explicit.
- Run the narrowest relevant existing tests and extend the nearest relevant test before creating new test infrastructure.
- Stop and re-scope before adding an unexpected dependency, service, public API, schema, storage or wire-format change, duplicate implementation, unrelated file, or speculative cleanup.
- Finish with only necessary files changed and no debug code, backup copies, scratch files, or dead paths.

## Working Modes

- Default to bounded execution inside the current approved task; keep the Scope Guard plan internal unless Moeed asks for it or a real boundary emerges.
- Use a visible plan for a material architectural decision, protected effect, or genuine scope expansion—not an arbitrary file count.
- Use one worker by default. Split only genuinely independent work, with one writer per file and branch.
- Self-correct with the named build or tests before reporting, and summarise the verified outcome plainly.

## Decision Boundaries

- Decide safe reversible implementation details within the requested outcome.
- Ask only when a material ambiguity changes the outcome or when the work crosses the controlling session's protected-action boundary.
- Treat new dependencies, database or storage mutations, schema/API changes, auth/security changes, deployment, destructive Git/process actions, and external effects as boundaries unless already explicitly authorised.
- This file never grants authority beyond the controlling session and profile policy.

---

## Session Workflow

- Hands-on work runs one session per task or problem.
- Every session starts from the product's GitHub issue.
- Every session ends by updating that issue and its status on the Guru products board (`https://github.com/users/moeedahmed/projects/2`), and checking that `AGENTS.md` is current.
- Write durable decisions into this repository's `AGENTS.md` (section 5) or `docs/` — nothing that matters lives only in a chat.
- Do not add `CLAUDE.md`, `.claude/CLAUDE.md`, or `CLAUDE.local.md`; `AGENTS.md` is the sole repo instructions file.

<!-- product-standard:start (master copy: moeedahmed/agents skills/product-standards/references/product-standard.md; edit there, not here) -->
## EM Gurus product standard

Applies to every EM Gurus product. Where this file says something stricter above, the stricter rule wins.

- **Build:** keep this repo's stack; meet the house quality bar (clean build, critical-path tests, no Critical/High security findings, visual checks at mobile and desktop width); put deterministic logic in code with a test that fails if it regresses.
- **Release:** a task from Moeed is already approved. Merge the latest main, run this repo's full checks, release, confirm it is actually live, then tell Moeed in one line that it is done and live so he can test. Never force-push. A feature switched off by default is fine to release.
- **Still ask first** (one tappable question, recommendation marked): deleting user data, changing stored passwords or keys, database changes that lose data, and anything sent to real users or the public.
- **Reliability:** keep a health check, error alerts and a known rollback path (last good version plus the exact command). If a release fails its checks or live proof, roll back or fix forward in the same run and say which.
- **Messages to Moeed:** first line is the point, plain English, short bullets. When done, give a short summary and close your own thread.
- **Marketing voice:** anything written as Moeed or for the public follows the `moeed-voice` skill; posting or sending it still needs his yes.
<!-- product-standard:end -->

## Tracking work (Moeed, 11 Dec 2026, Linear PRO-87)

Tie every coding session in this repo to one GitHub issue here, and close it from the PR (`Fixes #n`). Log follow-ups as issues in this repo, never in a local to-do, TODO or plan file, the agent's own task list or Google Tasks (Google Tasks holds only Moeed's own to-dos). In-session checklists are fine while working. Non-code agent work goes in Linear (team PRO, the owning bot's label).
