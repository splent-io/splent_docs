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
splent env:set forge
splent env:set pypi
```

### Examples

Run the interactive wizard, a menu over the two subcommands.

```
splent env:set --wizard
```

Set only the forge credentials.

```
splent env:set forge
```

---

## Options

| Option | Description |
|--------|-------------|
| `--wizard` | Run the interactive menu (forge credentials, PyPI token, exit) until you choose Exit. |

---

## Subcommands

| Subcommand | Prompts for | Writes |
|------------|-------------|--------|
| `forge` | Username and access token (hidden) for the forge the workspace uses | `SPLENT_FORGE_USER`, `SPLENT_FORGE_TOKEN` (`GITHUB_USER` and `GITHUB_TOKEN` when `SPLENT_FORGE_HOST=github.com`) |
| `pypi` | PyPI token (hidden) | `TWINE_USERNAME=__token__`, `TWINE_PASSWORD` |

`github` is a hidden alias of `forge`, kept for scripts that used the old name. The variables written are the ones the rest of the CLI reads. `feature:release`, `product:release`, `check:pypi` and `check:env` all resolve the PyPI token from `TWINE_PASSWORD` (or `PYPI_PASSWORD`), and the forge commands read `SPLENT_FORGE_TOKEN` first. See [`tokens:setup`](/cli/tokens-setup) for how to obtain each token.

{: .note }
> The product environment (dev or prod) is not set here. `product:up` and
> `product:deploy` write `SPLENT_ENV` into the product's `docker/.env`
> themselves. See [`product:env`](/cli/product/env).

Without a subcommand or `--wizard`, `splent env:set` does nothing and prints
nothing. Run `splent env:set --help` to see the subcommands.

---

## Description

Reads the current `.env`, prompts for the values, and writes the file back
in the workspace root. Rewriting the file keeps every `KEY=value` line but
drops comments and blank lines.

The command reminds you to run `source .env` afterwards. Inside the CLI
container that step matters. The shell exported the previous values when you
entered it, and the CLI never lets `.env` override a variable the shell
already holds, so a changed token stays stale in that shell until you source
the file or open a new shell. A variable that was not in `.env` before needs
no reload. See [Reloading after an edit](/cli/tokens-setup#reloading-after-an-edit).
