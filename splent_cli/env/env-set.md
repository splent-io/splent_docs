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

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`env:set` asks for the credentials of a forge, or for your PyPI token, and writes them into the workspace `.env`. [`env:tokens`](/cli/env/tokens) explains how to get each token.

```bash
splent env:set forge
```

```
git.splent.io username: splent-dev
git.splent.io access token:
✔ git.splent.io configuration updated.

Remember to reload environment variables:
   source .env
```

The token does not show while you type it.

| Command | Asks for | Writes |
|---------|----------|--------|
| `splent env:set forge` | The host, when the selected product uses more than one, then username and access token | `SPLENT_FORGE_USER` and `SPLENT_FORGE_TOKEN` for the default host, `GITHUB_USER` and `GITHUB_TOKEN` for github.com. [check:forge](/cli/check/github#reference) lists them all |
| `splent env:set forge --host github.com` | Username and access token | The variables of that host |
| `splent env:set pypi` | PyPI token | `TWINE_USERNAME=__token__` and `TWINE_PASSWORD` |
| `splent env:set --wizard` | Either, from a menu | The same |

`splent env:set` alone does nothing.

---

## Reloading your shell

`.env` never overrides a variable your shell already holds. After changing a token, run `source .env` or open a new shell. A variable new to `.env` needs no reload. See [Reloading after an edit](/cli/env/tokens#reloading-after-an-edit).

---

## What changes in `.env`

- A variable already defined is updated in place, and a later duplicate of it is dropped. A new one is appended. Every other line stays, comments included.
- A value with a newline is refused.
- A failed write stops with `Could not write <path> (<reason>). The previous file is unchanged.`
- When the CLI reads another variable before the ones it writes, `env:set forge` removes that one and says so. On a workspace whose default host is github.com, that means `SPLENT_FORGE_USER` and `SPLENT_FORGE_TOKEN`. If your shell exports one of them, it tells you to `unset` it.

`SPLENT_ENV`, dev or prod, is not set here. `product:up` and `product:deploy` write it into the product's `docker/.env` (see [`product:env`](/cli/product/env)).
