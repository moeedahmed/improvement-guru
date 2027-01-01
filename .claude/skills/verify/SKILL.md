---
name: verify
description: Load before calling any change to Improvement Guru done, and as the local merge gate. Gives setup, targeted tests, the CLI user flow, the full run and the evidence to return.
---

# Verify Improvement Guru

Product, safety and data rules: [PRODUCT](../../../docs/PRODUCT.md), [SECURITY](../../../docs/SECURITY.md), [SAFETY.md](../../../SAFETY.md).

## Setup

Python 3.11 to 3.14, Git, `gitleaks`, and network access for the install. There is no lockfile; the package has no runtime dependencies. Install into a virtual environment (`.venv/` is gitignored), from the repo root:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python3 -m pip install -e ".[dev]" bandit pip-audit
```

The install smoke test builds without network access, so at least one Python 3.11+ on the machine (outside the virtual environment) needs `setuptools` and `wheel`.

## While working

If available, use the external `select-tests.py` helper to select tests for changed files.
Otherwise use the table below. Run the full gate before handoff.

| Touched | Command |
| --- | --- |
| `improvement_guru/charts.py` | `python3 -m pytest -q tests/test_charts.py` |
| `improvement_guru/deid.py` | `python3 -m pytest -q tests/test_deid.py tests/test_redaction_properties.py` |
| `improvement_guru/scaffold.py`, `templates/` | `python3 -m pytest -q tests/test_scaffold.py` |
| `improvement_guru/sources.py`, `standards/` | `python3 -m pytest -q tests/test_sources.py` |
| `improvement_guru/cli.py` | `python3 -m pytest -q tests/test_agent_interface.py` |
| `improvement_guru/paths.py` | `python3 -m pytest -q tests/test_paths.py` |
| `pyproject.toml`, `MANIFEST.in` | `python3 -m pytest -q tests/test_packaging.py` |
| `scripts/`, `skills/`, `examples/` | `python3 -m pytest -q tests/test_release_check.py` |
| `.claude/skills/verify/SKILL.md` | `python3 -m pytest -q tests/test_verify_skill.py` |

`./scripts/verify_changed.sh` is the quick whole-repo gate.

## Test-growth cap

Baseline from `wc -l improvement_guru/*.py` and `wc -l tests/*.py` is 1,093 implementation
lines and 1,389 test lines (1.27× tests per implementation line). Aim for a soft cap
of 1.0× on new work. Explain extra coverage for safety or regressions and keep
behavioural tests even when the ratio exceeds the cap.

## Run the app

A command-line tool: no server, port, account or token. It runs offline.

```bash
improvement-guru --help
```

Ready when it exits 0 and prints the command list.

## One real user flow

Start a UK project, scan and redact the synthetic ward export, then annotate a run chart. The scripted form is the last part of the Gate command. Expect:

- `new` writes a project folder containing `source-map.md`.
- `deid scan` exits 1 and reports `NHS_NUMBER` among other findings.
- `deid redact` writes a copy without the planted identifiers.
- `charts run-chart` writes a CSV with `qip_` columns and reports at least one shift.

Use only the files in `examples/` or other synthetic data.

## Full run, once at the end

1. Run the Gate command below. It runs `scripts/verify_release.sh` (pytest, `compileall`, release check, packaged install smoke, source list dry run), the `bandit` and `pip-audit` scans from the Security workflow, and the user flow. The repo has no linter or type checker.
2. Scan the working tree (tracked and new files, not ignored ones) and the branch commits:

```bash
tree=$(mktemp -d)
git ls-files -z -co --exclude-standard | xargs -0 tar -cf - | tar -xf - -C "$tree"
gitleaks dir "$tree" --redact
gitleaks git . --redact --log-opts="origin/main..HEAD"
```

## Gate command

```sh
tmp=$(mktemp -d)
py=$(command -v python3.14 || command -v python3.13 || command -v python3.12 || command -v python3.11)
if command -v uv >/dev/null 2>&1; then
  export UV_CACHE_DIR="${XDG_CACHE_HOME:-$HOME/.cache}/uv"
  uv venv --python "$py" "$tmp/venv"
  uv pip install --python "$tmp/venv/bin/python" -e ".[dev]" pip setuptools wheel bandit pip-audit
else
  "$py" -m venv "$tmp/venv"
  "$tmp/venv/bin/python" -m pip install -q -e ".[dev]" setuptools wheel bandit pip-audit
fi
export PATH="$tmp/venv/bin:$PATH"

python3 -m bandit -r improvement_guru -q & bandit_pid=$!
python3 -m pip_audit --skip-editable --cache-dir "$tmp/pip-audit" & audit_pid=$!
./scripts/verify_release.sh
wait "$bandit_pid"
wait "$audit_pid"

echo "== user flow =="
flow="$tmp/flow"
mkdir "$flow"
improvement-guru new "$flow/my_audit" --profile uk
test -s "$flow/my_audit/source-map.md"
rc=0
improvement-guru deid scan examples/synthetic_ward_audit.csv > "$flow/scan.txt" || rc=$?
cat "$flow/scan.txt"
test "$rc" -eq 1
grep -q NHS_NUMBER "$flow/scan.txt"
improvement-guru deid redact examples/synthetic_ward_audit.csv --out "$flow/redacted.csv"
test -s "$flow/redacted.csv"
if grep -qE '999 000 0018|alex\.fake@example\.nhs\.uk' "$flow/redacted.csv"; then exit 1; fi
improvement-guru charts run-chart examples/synthetic_ed_flow_qip.csv \
  --value-column median_time_to_initial_assessment_minutes --date-column week \
  --baseline-points 4 --out "$flow/run_chart.csv" | tee "$flow/chart.txt"
grep -qE 'shifts=[1-9]' "$flow/chart.txt"
grep -q qip_shift_signal "$flow/run_chart.csv"
echo "== gate OK: $flow =="
```

## Post-merge live QA

From the merged checkout with its CLI installed as in Setup, run this offline
probe using only the synthetic examples.

```sh
set -eu
flow=$(mktemp -d)
improvement-guru new "$flow/my_audit" --profile uk
test -s "$flow/my_audit/source-map.md"
rc=0
improvement-guru deid scan examples/synthetic_ward_audit.csv > "$flow/scan.txt" || rc=$?
cat "$flow/scan.txt"
test "$rc" -eq 1
grep -q NHS_NUMBER "$flow/scan.txt"
improvement-guru deid redact examples/synthetic_ward_audit.csv --out "$flow/redacted.csv"
test -s "$flow/redacted.csv"
if grep -qE '999 000 0018|alex\.fake@example\.nhs\.uk' "$flow/redacted.csv"; then exit 1; fi
improvement-guru charts run-chart examples/synthetic_ed_flow_qip.csv \
  --value-column median_time_to_initial_assessment_minutes --date-column week \
  --baseline-points 4 --out "$flow/run_chart.csv" > "$flow/chart.txt"
grep -qE 'shifts=[1-9]' "$flow/chart.txt"
grep -q qip_shift_signal "$flow/run_chart.csv"
```

If the external QA runner is installed, replace `<SHA>` with the merged commit in
`post-merge-live-qa.py --repo moeedahmed/improvement-guru --commit <SHA> --base main --from-skill`.

## Evidence to return

| Check | Command | Result | Log or screenshot path |
| --- | --- | --- | --- |
| Tests, compile, release and install smoke | Gate command | pass or fail, test count | log in a temp folder |
| `bandit`, `pip-audit` | Gate command | pass or fail | same log |
| User flow | Gate command | pass or fail | same log |
| Secrets | `gitleaks` (two scans) | pass or fail | terminal output |

Keep logs in a temp folder. Do not commit them.

## If something fails

At most 3 attempts per failing test, then stop and report the root cause and options. Never skip, weaken or delete a test to get a pass. Say what was not covered: this run uses one Python version on one operating system (CI covers Windows, Linux and macOS on 3.11 to 3.14), and does not check that source links are live.

When a bug gets past these checks (found in review, by Moeed, by a QA agent or live), its fix PR says why they missed it, such as never running the app, a wrong test or a missing kind of input. It also adds the cheapest lasting guard: a property test, a lint rule or a step in this file.

Clean up only processes this run started, by PID.
