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

Asks for the forge or PyPI credentials and writes them into the workspace `.env`, under the names the rest of the CLI reads. [`tokens:setup`](/cli/tokens-setup) explains how to get each token.

---

## Example

```
splent env:set forge
splent env:set pypi
```

A menu over both, until you choose Exit.

```
splent env:set --wizard
```

Without a subcommand or `--wizard`, `splent env:set` does nothing and prints nothing.

## Subcommands

| Subcommand | Asks for | Writes |
|------------|----------|--------|
| `forge` | Username and access token (hidden) for the forge the workspace uses | `SPLENT_FORGE_USER`, `SPLENT_FORGE_TOKEN`, or `GITHUB_USER` and `GITHUB_TOKEN` when `SPLENT_FORGE_HOST=github.com` |
| `pypi` | PyPI token (hidden) | `TWINE_USERNAME=__token__`, `TWINE_PASSWORD` |

`github` is a hidden alias of `forge`. The subcommands exist under `env:set` only: up to CLI 1.44 they were top-level commands too (forge, pypi and github, with no namespace), which nothing called. The forge commands read `SPLENT_FORGE_TOKEN` first, and `feature:release`, `product:release`, `check:pypi` and `check:env` read the PyPI token from `TWINE_PASSWORD` (or `PYPI_PASSWORD`).

---

## What it does

1. Asks for the values.
2. Edits `.env` line by line. Comments, blank lines, the order and every untouched line stay. A variable already defined is updated in place, keeping an `export ` prefix, and a later duplicate of it is dropped. A new one is appended. A value with a newline is refused.
3. Replaces the file in one atomic write that keeps its mode and owner. A failed write stops with `Error: Could not write <path> (<reason>). The previous file is unchanged.`
4. Reminds you to run `source .env`.

That last step matters inside the CLI container. The shell exported the old values when you entered it, and `.env` never overrides a variable the shell holds, so a changed token stays stale until you source the file or open a new shell. A variable new to `.env` needs no reload. See [Reloading after an edit](/cli/tokens-setup#reloading-after-an-edit).

## Special cases

- **`forge` on github.com.** It also removes `SPLENT_FORGE_USER` and `SPLENT_FORGE_TOKEN` from `.env`, because the CLI reads them before `GITHUB_USER` and `GITHUB_TOKEN`, and says so (`it` instead of `they` when only one was there).
  ```
  Removed SPLENT_FORGE_USER and SPLENT_FORGE_TOKEN from .env. On github.com they would take precedence over GITHUB_USER and GITHUB_TOKEN and keep the old credentials in use.
  ```
  If your shell exported either one itself, it adds a line such as ``This shell still exports SPLENT_FORGE_TOKEN. Run `unset SPLENT_FORGE_TOKEN` or open a new shell.``
- **The product's environment** (dev or prod) is not set here. `product:up` and `product:deploy` write `SPLENT_ENV` into the product's `docker/.env`. See [`product:env`](/cli/product/env).
