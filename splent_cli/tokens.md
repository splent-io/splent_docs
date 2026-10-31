---
layout: default
title: tokens:setup
parent: SPLENT CLI
permalink: /cli/tokens-setup
nav_order: 24
---

# tokens:setup
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Introduction

`tokens:setup` prints how to get the forge and PyPI tokens you need to release and to run the checks. The steps follow the forge your workspace uses. It takes no options.

```bash
splent tokens:setup
```

```
  Required tokens for SPLENT
  ────────────────────────────────────────────────────────

  SPLENT_FORGE_TOKEN
  Used by: feature:release, feature:versions, feature:upgrade,
           feature:search, check:forge

  How to get it:
    1. Go to git.splent.io → Settings → Applications
       → Access Tokens
    2. Generate new token
    3. Enable scopes: write:repository, write:organization and write:package (product images go to the forge registry)
    4. Copy the token (shown only once)

  Add to your .env:
    SPLENT_FORGE_USER=<your git.splent.io username>
    SPLENT_FORGE_TOKEN=xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx

  ────────────────────────────────────────────────────────

  TWINE_USERNAME + TWINE_PASSWORD
  Used by: feature:release, check:pypi

  How to get it:
    1. Go to pypi.org → Account settings → API tokens
    2. Add API token
    3. Scope: 'Entire account' or limit to a specific project
    4. Copy the token (shown only once)

  Add to your .env:
    TWINE_USERNAME=__token__
    TWINE_PASSWORD=pypi-xxxxxxxxxxxxxxxxxxxxxxxxxxxx

  Note: TWINE_USERNAME is always the literal string __token__,
        not your PyPI username.

  ────────────────────────────────────────────────────────

  The CLI reads .env on every run, nothing to reload.
  (A variable exported in your shell takes precedence over .env.)

  Then verify:
    splent check:forge
    splent check:pypi
```

Put the tokens in the workspace `.env`, then run the two checks it names.

---

## The forge token
{: #the-forge-token }

Every release, [`product:release`](/cli/product/release) included, and every clone of a private repository use it. `write:package` lets `product:release` push the product image to the forge's registry.

Set `SPLENT_FORGE_USER` too. [`check:forge`](/cli/check/github) compares it with the token's owner and stops when it is missing.

The CLI never writes the token into a git URL. git gets it per command as an HTTP header for the forge host, which needs git 2.31 or later.

### Another Forgejo or Gitea

```
SPLENT_FORGE_HOST=git.example.org
SPLENT_FORGE_SSH_PORT=2222
SPLENT_FORGE_USER=your-username
SPLENT_FORGE_TOKEN=xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
```

Create the token on that host with the same steps. The other forge settings have defaults.

| Variable | Default |
|----------|---------|
| `SPLENT_FORGE_HOST` | `git.splent.io` |
| `SPLENT_FORGE_SSH_HOST` | `SPLENT_FORGE_HOST` |
| `SPLENT_FORGE_SSH_PORT` | `2223` on git.splent.io, `22` anywhere else |
| `SPLENT_FORGE_API` | `https://<host>/api/v1`, or `https://api.github.com` for github.com |
| `SPLENT_FORGE_KIND` | `github` for github.com, `forgejo` for anything else |
| `SPLENT_CLONE_TRANSPORT` | Unset, clones try SSH and then HTTPS. Set `https` on a machine with no SSH key, such as a CI runner |

### github.com

```
SPLENT_FORGE_HOST=github.com
GITHUB_USER=your-username
GITHUB_TOKEN=ghp_xxxxxxxxxxxxxxxxxxxxxxxxxxxx
```

With this host the command prints GitHub's steps. Create a classic personal access token with the `repo` scope. The CLI reads `SPLENT_FORGE_TOKEN` and `SPLENT_FORGE_USER` first on every forge, and falls back to `GITHUB_TOKEN` and `GITHUB_USER`.

---

## The PyPI token

`TWINE_USERNAME` is always `__token__`. `PYPI_USERNAME` and `PYPI_PASSWORD` work too.

A project-scoped token uploads only that project. Releasing a package that is not on PyPI yet creates the project, which needs an account-wide token and counts against PyPI's [new-project limits](/cli/release#pypi-new-project-limits).

---

## Reloading after an edit
{: #reloading-after-an-edit }

The CLI reads `.env` on every run, but a variable your shell exports wins over the file. Inside the CLI container this matters, since `make cli` exports every variable of `.env` when you enter.

So after you change a value there, by hand or with [`env:set`](/cli/env/set), run `source .env` or open a new shell with `make cli`. A key that was not in the file when you entered needs nothing. On the host nothing exports `.env`, so saving the file is enough.

[`env:show`](/cli/env/show) tells you which case you are in. `loaded but differs` is a stale shell export.

---

## Credentials it does not cover

| Credential | Where it comes from |
|------------|---------------------|
| The SPLENT marketplace token | [`splent login`](/cli/marketplace/login), stored in `.splent/credentials.json`, never in `.env`. Only [`spl:publish`](/cli/spl/publish) needs it |
| A UVLHub API key | None. The marketplace holds one for everybody, so you never generate your own. Reading a model needs no account |
| `DOCKERHUB_USERNAME`, `DOCKERHUB_PASSWORD` | Set them in `.env` by hand when a product lists `dockerhub` under `registries` or `mirrors` (see [Image registries](/cli/product/release#image-registries)) |

---

## See also

- [`check:forge`](/cli/check/github) checks the forge token and the connection.
- [`check:pypi`](/cli/check/pypi) checks the PyPI credentials.
