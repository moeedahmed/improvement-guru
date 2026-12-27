# Product

**New here? Read [AGENTS.md](../AGENTS.md) first.** To check a change: `./scripts/verify_changed.sh`, then open a pull request; GitHub's own checks must pass too. Releases follow [RELEASE_PROCESS.md](RELEASE_PROCESS.md), and tags or public announcements need Moeed's explicit approval.

## Goal

A local, open-source starting point for healthcare quality improvement and clinical audit: project scaffolds grounded in named sources, run-chart annotation, and assistive identifier checks, from one command line.

## Users

- Doctors and clinical teams starting a quality improvement project or audit.
- Agents and agent builders who call the command line or copy the static guides in `skills/`.

## What must not break

- `new` creates the project files, including the source map, for every profile (`global`, `uk`, `us`, `canada`, `australia`) and never overwrites an existing folder.
- Run-chart shift and trend rules stay named, explicit and correct.
- `deid scan` reports the supported patterns with masked previews; `deid redact` writes a separate copy and never changes the input or overwrites a file.
- Documented exit codes and output shapes ([agent interface](AGENT_INTERFACE.md)).
- The engine runs offline, with no account, telemetry, AI calls or runtime dependencies.
- The [safety boundaries](../SAFETY.md): not proof of anonymisation, not clinical decision support, not governance approval.
- The package installs on Python 3.11 to 3.14 on macOS, Linux and Windows.

## Not in scope

A server, database, dashboard, hosted service or MCP server. See [positioning](PRODUCT_POSITIONING.md).
