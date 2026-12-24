# Threat model

Reporting issues: see the [security policy](../SECURITY.md). Clinical and governance boundaries: see [SAFETY.md](../SAFETY.md). This file does not change either.

Improvement Guru is a public, local command-line tool. It has no server, database, sign-in, telemetry or runtime dependencies.

## Public or synthetic, fine to use

- Everything in this repository: source, `standards/`, `templates/`, `skills/`, `checklists/`.
- `examples/`: synthetic data with planted fake identifiers. NHS numbers use the `999` test range.
- New synthetic fixtures that follow the same rules.

## Fine without asking

- Read, edit and test code and docs on a branch.
- Run every CLI command on synthetic data, writing to temp folders.
- Install dependencies into a virtual environment; run tests, scans and the release gate.
- Run `scripts/check_sources.py`, including the live form, which only requests the listed public URLs.

## Needs the maintainer's yes

- A tag, release, package upload or public announcement.
- A new runtime dependency, network call, service, telemetry or stored data.
- Weakening a safety statement, de-identification rule, test or CI check.

## Real risks, ranked

1. Someone trusts the scanner as anonymisation and shares real patient data. Keep the limits stated wherever the scanner is described.
2. Real patient, staff or incident data is committed to a public repository, in a fixture, log, issue or screenshot.
3. A detector or redaction regression leaves identifiers in the output copy.
4. Unsafe file handling: overwriting an input or an existing file, or spreadsheet formulas in untrusted CSV content reaching an output file.
5. A wrong run-chart signal or stale source link misleads a project.
6. A compromised build or CI dependency. The engine itself uses only the standard library.

## Secrets, user data, auth

- The tool needs no keys, tokens or environment variables. Commit none.
- User files stay on the user's machine. Nothing is uploaded.
- No accounts or authentication exist.
