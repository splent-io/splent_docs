---
layout: default
title: env:set
parent: Environment
grand_parent: SPLENT CLI
permalink: /cli/env/set
nav_order: 1
---

# env:set
{: .no_toc }

Set a few workspace `.env` variables interactively.

---

## Usage

```
splent env:set --wizard
splent env:set mode
splent env:set github
splent env:set pypi
```

### Examples

Run the interactive wizard, a menu over the three subcommands.

```
splent env:set --wizard
```

Set only the forge credentials.

```
splent env:set github
```

---

## Options

| Option | Description |
|--------|-------------|
| `--wizard` | Run the interactive menu (mode, forge credentials, PyPI token, exit) until you choose Exit. |

---

## Subcommands

| Subcommand | Prompts for | Writes |
|------------|-------------|--------|
| `mode` | `dev` or `prod` | `SPLENT_MODE` |
| `github` | Username and access token (hidden) | `GITHUB_USER`, `GITHUB_TOKEN` |
| `pypi` | PyPI token (hidden) | `PYPI_USERNAME=__token__`, `PYPI_TOKEN` |

{: .warning }
> These subcommands predate the current variable names and write what is
> in the table, nothing else.
>
> - `mode` writes `SPLENT_MODE`. The rest of the CLI reads `SPLENT_ENV`,
>   so select the environment with [`product:env`](/cli/product/env) or
>   edit `SPLENT_ENV` in `.env`.
> - `github` writes the token as `GITHUB_TOKEN`, which the CLI reads only
>   when `SPLENT_FORGE_TOKEN` is unset. If `.env` already has a
>   `SPLENT_FORGE_TOKEN`, that one keeps winning.
> - `pypi` writes `PYPI_TOKEN`, which the release pipeline does not read.
>   It reads `TWINE_PASSWORD` or `PYPI_PASSWORD`. Set one of those in `.env`
>   instead, see [`tokens:setup`](/cli/tokens-setup).

---

## Description

Reads the current `.env`, prompts for the values, and writes the file back
in the workspace root. Rewriting the file keeps every `KEY=value` line but
drops comments and blank lines. Run `source .env` afterwards (the command
reminds you) so the current shell sees the new values.
