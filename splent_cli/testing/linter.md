---
layout: default
title: linter
parent: Testing
grand_parent: SPLENT CLI
permalink: /cli/testing/linter
nav_order: 3
---

# linter
{: .no_toc }

Run Ruff to lint and optionally auto-fix and reformat the project.

---

## Usage

```
splent linter [--fix] [--target <target>]...
```

### Examples

Lint everything:

```
splent linter
```

Lint and auto-fix + reformat everything:

```
splent linter --fix
```

Lint only the CLI:

```
splent linter --target cli
```

Fix only the app and its features:

```
splent linter --fix --target app --target features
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
| `cli` | SPLENT CLI source (`splent_cli/src/splent_cli`) |
| `framework` | SPLENT Framework source (`splent_framework/src/splent_framework`) |
| `app` | Active product source (`<product>/src/<product>`) |
| `features` | All installed features (`<product>/features/`) — symlinks are resolved automatically |

---

## Description

Without `--fix` the command runs:
- `ruff check` — reports lint violations
- `ruff format --check` — reports files that need reformatting (without modifying them)

With `--fix` the command runs:
- `ruff check --fix` — fixes auto-fixable lint issues
- `ruff format` — reformats all code

Exits with code `2` if any lint or format check fails, making it suitable for use in CI pipelines.
