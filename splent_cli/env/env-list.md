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

`env:list` lists the variables of the workspace `.env`, with sensitive values masked, and marks the ones your shell has with another value.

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

| Argument or option | Description |
|--------------------|-------------|
| `FILTER` | Only the names containing this text, ignoring case, as in `splent env:list FORGE` |
| `--keys-only` | Print the names only, one per line |
| `--no-mask` | Show sensitive values in plain text |
| `--unset` | Only the variables the shell did not export |

---

## Reading the listing
{: #what-it-shows }

| Indicator | Meaning |
|-----------|---------|
| `✔` | The shell exported it with the `.env` value |
| `≠` | The shell exported another value, shown below. The CLI keeps reading the shell's until you run `source .env` |
| `·` | Only in `.env`. The CLI still reads it from the file |

The indicators compare the file with what your shell exported when the command started. The CLI container's shell exports `.env` once, when you enter it, so an edit made since then shows as `≠` and a new variable as `·`. See [Reloading after an edit](/cli/env/tokens#reloading-after-an-edit).

It reads `$WORKING_DIR/.env`, which is `/workspace/.env` in the CLI container, and exits 1 without one. The credentials of every host go under **Forge credentials**. The rest are grouped by prefix, `SPLENT_`, `PYPI_`, `DB_`, `REDIS_`, `MAIL_`, `AWS_` and `CELERY_`, and what is left goes under **Other**.

Names containing `SECRET`, `PASS`, `PWD`, `TOKEN`, `KEY` or `CREDENTIAL` are masked. A value under 12 characters prints as `****`, and a longer one keeps at most its first and last four characters, never more than a quarter of it. The password inside a URI (`scheme://user:password@host`) becomes `****`.
