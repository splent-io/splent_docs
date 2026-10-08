---
layout: default
title: env:list
parent: Environment
grand_parent: SPLENT CLI
permalink: /cli/env/list
nav_order: 3
---

# env:list
{: .no_toc }

List variables defined in the active `.env` file, grouped by category.

---

## Usage

```
splent env:list [FILTER] [--keys-only] [--no-mask] [--unset]
```

| Argument / Option | Description |
|-------------------|-------------|
| `FILTER` | Optional. Show only variables whose name contains this string (case-insensitive). |
| `--keys-only` | Print variable names only, one per line. Useful for scripting. |
| `--no-mask` | Show sensitive values in plain text instead of masking them. |
| `--unset` | Show only variables that are defined in `.env` but not currently set in the process environment. |

---

## Examples

List everything.

```
splent env:list
```

Show only the forge variables.

```
splent env:list FORGE
```

Check what is still missing from the environment.

```
splent env:list --unset
```

Get variable names only (for scripting).

```
splent env:list --keys-only
```

### Example output

```
  SPLENT
    ✔ SPLENT_APP           sample_splent_app
    ✔ SPLENT_ENV           dev
    ✔ SPLENT_FORGE_TOKEN   3f9a****1c

  GitHub
    ✔ GITHUB_USER   splent-dev

  PyPI
    · PYPI_PASSWORD   pypi****0b
    · PYPI_USERNAME   __token__

  Database
    ✔ DB_HOST       db
    ✔ DB_NAME       sample_splent_app
    ✔ DB_PASSWORD   ********

  Redis
    ✔ REDIS_URL   redis://redis:6379/0

  10 variable(s) in /workspace/.env  (sensitive values masked)
```

---

## Status indicators

Each line shows a one-character indicator.

| Symbol | Meaning |
|--------|---------|
| `✔` | Variable is set in the current environment and matches the `.env` value. |
| `≠` | Variable is set in the current environment but its value differs from `.env`. |
| `·` | Variable is defined in `.env` but not set in the current environment. The CLI still reads it from the file. |

---

## Description

Reads the workspace `.env` (`$WORKING_DIR/.env`, `/workspace/.env` in the CLI container) and groups variables by well-known prefix categories (SPLENT_, GITHUB_, PYPI_, DB_, REDIS_, MAIL_, AWS_, CELERY_). The `SPLENT_FORGE_*` variables therefore appear under SPLENT. Variables that do not match any category are listed under **Other**.

Sensitive keys (those containing `TOKEN`, `SECRET`, `PASSWORD`, `KEY`, `PWD`, or `PASS` in their name) are masked by default (the first four and last two characters are kept for values longer than ten characters). Use `--no-mask` to reveal the actual values.

The indicators compare the file with the process environment. Inside the CLI container the shell exports every variable `.env` held when you entered it, so `≠` marks a value edited since then, which the CLI keeps reading from the shell until you run `source .env`, and `·` usually marks a variable added since then, which the CLI reads from the file without any reload. See [Reloading after an edit](/cli/tokens-setup#reloading-after-an-edit).

---

## Difference from env:show

| | `env:list` | `env:show` |
|---|---|---|
| Output style | Grouped by category | Flat, line by line |
| Primary use | Quick daily overview | Diagnosing load vs. file mismatches |
| Filtering | `FILTER` argument, `--unset` | n/a |
| Scripting support | `--keys-only` | n/a |

Use `env:show` when you need to diagnose why a variable is not behaving as expected. Use `env:list` for a clean snapshot of what is in your `.env`.
