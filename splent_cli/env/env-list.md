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

Lists the variables of the workspace `.env`, grouped by category, with sensitive values masked. Use it for a quick overview. [`env:show`](/cli/env/show) is the one for diagnosing why a variable does not behave.

---

## Example

```
splent env:list
```

```
  SPLENT
    ✔ SPLENT_APP           sample_splent_app
    ✔ SPLENT_ENV           dev
    ✔ SPLENT_FORGE_TOKEN   3f9a****0b1c
    ✔ SPLENT_FORGE_USER    splent-dev

  PyPI
    · PYPI_PASSWORD   pypi****AbTA
    · PYPI_USERNAME   __token__

  Database
    ✔ DB_HOST       db
    ✔ DB_NAME       sample_splent_app
    ✔ DB_PASSWORD   ****

  Redis
    ✔ REDIS_URL   redis://redis:6379/0

  10 variable(s) in /workspace/.env  (sensitive values masked)
```

Only the forge variables, or what the shell has not exported yet.

```
splent env:list FORGE
splent env:list --unset
```

## Options

| Option | Description |
|--------|-------------|
| `FILTER` | Optional. Only the variables whose name contains this text, ignoring case. |
| `--keys-only` | Print the names only, one per line, for scripts. |
| `--no-mask` | Show sensitive values in plain text. |
| `--unset` | Only the variables `.env` defines that the shell the command started from did not export. |

---

## What it shows

It reads `$WORKING_DIR/.env` (`/workspace/.env` in the CLI container) and groups the variables by prefix, `SPLENT_`, `GITHUB_`, `PYPI_`, `DB_`, `REDIS_`, `MAIL_`, `AWS_` and `CELERY_`, with the rest under **Other**. The `SPLENT_FORGE_*` variables fall under SPLENT.

| Indicator | Meaning |
|-----------|---------|
| `✔` | The shell exported it with the `.env` value |
| `≠` | The shell exported it with another value |
| `·` | Only in `.env`. The CLI still reads it from the file |

The indicators compare the file with what your shell exported when the command started, before the CLI loads `.env` itself. Inside the CLI container the shell exports `.env` once, when you enter it, reading it with python-dotenv instead of sourcing it, so `$`, backticks and spaces arrive literally and nothing in `.env` runs. So `≠` marks a value edited since then, which the CLI keeps reading from the shell until you run `source .env`, and `·` usually marks a variable added since then, which it reads from the file with no reload. See [Reloading after an edit](/cli/tokens-setup#reloading-after-an-edit).

Names containing `SECRET`, `PASS`, `PWD`, `TOKEN`, `KEY` or `CREDENTIAL` are masked. A value under 12 characters prints as `****`, and a longer one keeps at most its first and last four characters, never more than a quarter of it. The password inside a URI (`scheme://user:password@host`) becomes `****`.
