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

Runs Ruff over the workspace code, and with `--fix` fixes and reformats it. It exits `2` when a check fails, so it fits a CI pipeline.

---

## Example

```
splent lint
splent lint --fix
splent lint --target cli
splent lint --fix --target app --target features
```

It ends with `✔️  All checks passed.` or `✖  Some checks failed.`

## Options

| Option | Description |
|--------|-------------|
| `--fix` | Fix lint issues and reformat in one step. Without it, the command only reports. |
| `--target` | Limit the run to a target. Repeatable. All targets by default. |

| Target | Path linted |
|--------|-------------|
| `cli` | The workspace checkout of the CLI, `splent_cli/src/splent_cli`. Skipped when absent, never the installed package |
| `framework` | `splent_framework/src/splent_framework` |
| `app` | The active product, `<product>/src/<product>` |
| `features` | Every editable feature at the workspace root (`splent_feature_*/` with a `pyproject.toml`). Pinned features in `.splent_cache` are never linted |

---

## What it does

| Mode | Runs |
|------|------|
| Default | `ruff check` and `ruff format --check`, which report without changing files |
| `--fix` | `ruff check --fix` and `ruff format` |

A target whose directory is missing is dropped. When none is left it fails with `No valid target directories found.`
