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

On github.com, `env:set forge` also removes `SPLENT_FORGE_USER` and
`SPLENT_FORGE_TOKEN` from `.env`, because the CLI reads them before
`GITHUB_USER` and `GITHUB_TOKEN`. It then prints the following (with `it`
instead of `they` when only one was present).

```
Removed SPLENT_FORGE_USER and SPLENT_FORGE_TOKEN from .env. On github.com they would take precedence over GITHUB_USER and GITHUB_TOKEN and keep the old credentials in use.
```

If the shell the CLI was started from exported either one itself (not just
through `.env`), it adds a line such as
``This shell still exports SPLENT_FORGE_TOKEN. Run `unset SPLENT_FORGE_TOKEN` or open a new shell.``

`github` is a hidden alias of `forge`, kept for scripts that used the old name. The variables written are the ones the rest of the CLI reads. `feature:release`, `product:release`, `check:pypi` and `check:env` all resolve the PyPI token from `TWINE_PASSWORD` (or `PYPI_PASSWORD`), and the forge commands read `SPLENT_FORGE_TOKEN` first. See [`tokens:setup`](/cli/tokens-setup) for how to obtain each token.

{: .note }
> The product environment (dev or prod) is not set here. `product:up` and
> `product:deploy` write `SPLENT_ENV` into the product's `docker/.env`
> themselves. See [`product:env`](/cli/product/env).

Without a subcommand or `--wizard`, `splent env:set` does nothing and prints
nothing. Run `splent env:set --help` to see the subcommands.

---

## Description

Prompts for the values and writes them into the `.env` at the workspace
root. The file is edited line by line. Comments, blank lines, the order of
the variables and every line the command does not touch stay as they were.
A variable already defined is updated where it is, keeping an `export `
prefix, and a later duplicate definition of it is dropped so only one value
remains. A variable not defined yet is appended. A value containing a
newline is refused.

The file is replaced in one atomic write and keeps its mode and owner. If
the write fails, the command stops with
`Error: Could not write <path> (<reason>). The previous file is unchanged.`
and the old `.env` is intact.

The command reminds you to run `source .env` afterwards. Inside the CLI
container that step matters. The shell exported the previous values when you
entered it, and the CLI never lets `.env` override a variable the shell
already holds, so a changed token stays stale in that shell until you source
the file or open a new shell. A variable that was not in `.env` before needs
no reload. See [Reloading after an edit](/cli/tokens-setup#reloading-after-an-edit).
