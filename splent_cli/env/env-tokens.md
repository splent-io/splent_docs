---
layout: default
title: env:tokens
parent: Environment
grand_parent: SPLENT CLI
permalink: /cli/env/tokens
nav_order: 4
---

# env:tokens
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`env:tokens` prints how to get the forge and PyPI tokens you need to release and to run the checks. There is one section for the default host and one for every other host a feature of the selected product comes from.

```bash
splent env:tokens
```

```
  SPLENT_FORGE_TOKEN
  Used by: feature:release, feature:versions, feature:upgrade,
           marketplace:search, check:forge

  How to get it:
    1. Open https://git.splent.io/user/settings/applications
    2. Generate a new token
    3. Enable scopes write:repository, write:organization, write:package
    4. Copy the token (shown only once)

  Add to your .env:
    SPLENT_FORGE_USER=<your git.splent.io username>
    SPLENT_FORGE_TOKEN=xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx

  GITHUB_TOKEN
  Used to read private features on GitHub

  How to get it:
    1. Open https://github.com/settings/tokens
    2. Generate a new token
    3. Enable scopes repo, write:packages
    4. Copy the token (shown only once)

  Add to your .env:
    GITHUB_USER=<your github.com username>
    GITHUB_TOKEN=ghp_xxxxxxxxxxxxxxxxxxxxxxxxxxxx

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
```

Put the tokens in the workspace `.env`, then test them with [`check:forge`](/cli/check/github) and [`check:pypi`](/cli/check/pypi).

---

## The forge token
{: #the-forge-token }

Every release and every clone of a private repository use it. Set `SPLENT_FORGE_USER` too, since `check:forge` compares it with the token's owner. git gets the token as a header, never in a URL, which needs git 2.31 or later.

You need an account on git.splent.io. Registration is closed, and [Getting access](/contributing#getting-access) says how to ask for one.

### An SSH key
{: #ssh-key }

Optional. With a key registered on the forge, the CLI clones and pushes over SSH. git.splent.io answers SSH on port **443**.

```
ssh-keygen -t ed25519 -C "your_email@example.com"   # if you have no key
cat ~/.ssh/id_ed25519.pub     # add it on git.splent.io → Settings → SSH / GPG Keys
ssh -T -p 443 git@git.splent.io
```

### Another Forgejo or Gitea

```
SPLENT_FORGE_HOST=git.example.org
SPLENT_FORGE_SSH_PORT=2222
SPLENT_FORGE_USER=your-username
SPLENT_FORGE_TOKEN=xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
```

| Variable | Default |
|----------|---------|
| `SPLENT_FORGE_HOST` | `git.splent.io` |
| `SPLENT_FORGE_SSH_HOST` | `SPLENT_FORGE_HOST` |
| `SPLENT_FORGE_SSH_PORT` | `443` on git.splent.io, else `22` |
| `SPLENT_FORGE_API` | `https://<host>/api/v1` |
| `SPLENT_FORGE_KIND` | `github` for github.com, else `forgejo` |
| `SPLENT_CLONE_TRANSPORT` | SSH then HTTPS. Set `https` on a machine with no SSH key |

### github.com

```
SPLENT_FORGE_HOST=github.com
GITHUB_USER=your-username
GITHUB_TOKEN=ghp_xxxxxxxxxxxxxxxxxxxxxxxxxxxx
```

Create a classic token with the `repo` and `write:packages` scopes. Product images go to ghcr.io.

On any forge the CLI reads `SPLENT_FORGE_TOKEN` and `SPLENT_FORGE_USER` first, then `GITHUB_TOKEN` and `GITHUB_USER`. When the product also uses github.com, those two belong to GitHub only.

### Features from several forges

The variables above cover the default forge. Every other host a product takes [features from](/foundations/feature-sources) reads its own token, named after it.

```
SPLENT_TOKEN_github_com=ghp_xxxxxxxxxxxxxxxxxxxxxxxx
SPLENT_USER_github_com=your-username
SPLENT_TOKEN_gitlab_com=glpat-xxxxxxxxxxxxxxxxxxxx
```

`GITHUB_TOKEN`, `GH_TOKEN` and `GITLAB_TOKEN` work for their hosts as well. Each token is sent to its own host only.

---

## The PyPI token

With a token the username is always `__token__`, so you can leave `TWINE_USERNAME` out. `PYPI_USERNAME` and `PYPI_PASSWORD` work too. A project-scoped token uploads only that project. Creating a new project needs an account-wide token and counts against PyPI's [new-project limits](/cli/release#pypi-new-project-limits).

---

## Reloading after an edit
{: #reloading-after-an-edit }

A variable your shell exports wins over `.env`, and `make cli` exports `.env` when you enter the container. After you change a value there, by hand or with [`env:set`](/cli/env/set), run `source .env` or open a new `make cli`. On the host, saving the file is enough.

[`env:list`](/cli/env/list) marks a stale export with `≠`.

---

## Credentials it does not cover

| Credential | Where it comes from |
|------------|---------------------|
| The marketplace token | [`splent login`](/cli/marketplace/login), never `.env`. Only [`spl:publish`](/cli/spl/publish) needs it |
| A UVLHub API key | None. The marketplace holds one for everybody, so you never generate your own |
| `DOCKERHUB_USERNAME`, `DOCKERHUB_PASSWORD` | `.env`, when a product lists `dockerhub` among its [registries](/cli/product/release#image-registries) |
