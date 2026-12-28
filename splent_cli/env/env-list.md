---
layout: default
title: env:list
parent: Environment
grand_parent: SPLENT CLI
permalink: /cli/env/list
nav_order: 2
---

# env:list
{: .no_toc }

## Introduction

`env:list` lists the variables of the workspace `.env`, grouped by category, with sensitive values masked. It also says which ones your shell has with another value, which is why the CLI may read something other than the file.

```bash
splent env:list
```

```
  Forge credentials
    ✔ GITHUB_TOKEN         ghp_****x9Qe
    ✔ SPLENT_FORGE_TOKEN   3f9a****0b1c
    ✔ SPLENT_FORGE_USER    splent-dev

  SPLENT
    ✔ SPLENT_APP   sample_splent_app
    ≠ SPLENT_ENV   dev
      in the shell, prod

  PyPI
    · PYPI_PASSWORD   pypi****AbTA
    · PYPI_USERNAME   __token__

  Database
    ✔ DB_HOST       db
    ✔ DB_NAME       sample_splent_app
    ✔ DB_PASSWORD   ****

  Redis
    ✔ REDIS_URL   redis://redis:6379/0

  11 variable(s) in /workspace/.env  (sensitive values masked)
```

---

## Filtering by name

```bash
splent env:list FORGE
```

Only the variables whose name contains the text, ignoring case.

---

## Finding what your shell has not exported

```bash
splent env:list --unset
```

Only the variables `.env` defines that the shell the command started from did not export.

---

## Printing names only

```bash
splent env:list --keys-only
```

One name per line, for scripts. Add `--no-mask` to any listing to show sensitive values in plain text.

---

## Reading the listing
{: #what-it-shows }

It reads `$WORKING_DIR/.env`, which is `/workspace/.env` in the CLI container. The user and token of every host come first, under **Forge credentials**, whatever host they belong to. The rest are grouped by prefix, `SPLENT_`, `PYPI_`, `DB_`, `REDIS_`, `MAIL_`, `AWS_` and `CELERY_`, and what is left goes under **Other**.

| Indicator | Meaning |
|-----------|---------|
| `✔` | The shell exported it with the `.env` value |
| `≠` | The shell exported another value, shown below. The CLI keeps reading the shell's until you run `source .env` |
| `·` | Only in `.env`. The CLI still reads it from the file |

The indicators compare the file with what your shell exported when the command started. Inside the CLI container the shell exports `.env` once, when you enter it, so `≠` usually marks a value edited since then and `·` a variable added since then. See [Reloading after an edit](/cli/env/tokens#reloading-after-an-edit).

Names containing `SECRET`, `PASS`, `PWD`, `TOKEN`, `KEY` or `CREDENTIAL` are masked. A value under 12 characters prints as `****`, and a longer one keeps at most its first and last four characters, never more than a quarter of it. The password inside a URI (`scheme://user:password@host`) becomes `****`.

---

## Reference

| Argument or option | Description |
|--------------------|-------------|
| `FILTER` | Optional. Only the names containing this text, ignoring case |
| `--keys-only` | Print the names only, one per line |
| `--no-mask` | Show sensitive values in plain text |
| `--unset` | Only the variables the shell did not export |

Without a `.env` it exits 1.
