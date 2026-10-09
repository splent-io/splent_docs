---
layout: default
title: linter
command: lint
parent: Testing
grand_parent: SPLENT CLI
permalink: /cli/testing/linter
nav_order: 3
---

# lint
{: .no_toc }

Run Ruff to lint and optionally auto-fix and reformat the project. The command is `splent lint`.

---

## Usage

```
splent lint [--fix] [--target <target>]...
```

### Examples

Lint everything.

```
splent lint
```

Lint and auto-fix + reformat everything.

```
splent lint --fix
```

Lint only the CLI.

```
splent lint --target cli
```

Fix only the app and its features.

```
splent lint --fix --target app --target features
```

---

## Options

| Option | Description |
|--------|-------------|
| `--fix` | Auto-fix lint issues **and** reformat code in one step. Without this flag, the command only reports issues. |
| `--target` | Scope the run to one or more targets. Repeatable. Defaults to all targets. |

### Targets

| Target | Path linted |
|--------|-------------|
| `cli` | SPLENT CLI source, only the workspace checkout (`splent_cli/src/splent_cli`). When it is absent (CLI installed from PyPI or uv) the target is skipped, never the installed package |
| `framework` | SPLENT Framework source (`splent_framework/src/splent_framework`) |
| `app` | Active product source (`<product>/src/<product>`) |
| `features` | Every editable feature at the workspace root (`splent_feature_*/` with a `pyproject.toml`). Pinned features in `.splent_cache` are read-only and never linted |

A target whose directory is missing is dropped. If none remain, the
command fails with `No valid target directories found.`

---

## Description

Without `--fix` the command runs the following.
- `ruff check`. Reports lint violations
- `ruff format --check`. Reports files that need reformatting (without modifying them)

With `--fix` the command runs the following.
- `ruff check --fix`. Fixes auto-fixable lint issues
- `ruff format`. Reformats all code

It ends with `✔️  All checks passed.` or `✖  Some checks failed.`, and exits with code `2` if any lint or format check fails, making it suitable for use in CI pipelines.
