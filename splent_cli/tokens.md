---
layout: default
title: tokens:setup
parent: SPLENT CLI
permalink: /cli/tokens-setup
nav_order: 24
---

# tokens:setup
{: .no_toc }

Show step-by-step instructions for obtaining and configuring the tokens required by SPLENT commands.
{: .fs-4 .fw-300 }

---

## Usage

```
splent tokens:setup
```

No arguments or options.

---

## Description

Prints instructions for obtaining and setting up the two credentials that SPLENT needs.

| Token | Used by |
|-------|---------|
| `GITHUB_USER` + `GITHUB_TOKEN` | `feature:release`, `feature:clone`, `feature:versions`, `feature:upgrade`, `feature:search`, `feature:install`, `check:github` |
| `TWINE_USERNAME` + `TWINE_PASSWORD` | `feature:release`, `check:pypi` |

All tokens go in the **workspace `.env`** (loaded by the CLI container at startup).

### What this command deliberately does not cover

| Credential | Where it comes from instead |
|------------|----------------------------|
| The SPLENT marketplace token | [`splent login`](/cli/marketplace/login), which stores it per registry in `.splent/credentials.json`. It never goes in `.env`, and it is only needed by [`spl:publish`](/cli/spl/publish). |
| A UVLHub API key | Nowhere. There is no longer one to obtain. The marketplace holds a single key for everybody, and reading a model needs no account at all. |
| `DOCKERHUB_USERNAME` / `DOCKERHUB_PASSWORD` | Set them in `.env` by hand. [`product:release`](/cli/product/release) is the only command that publishes an image. |

---

## GITHUB_TOKEN

A GitHub **Personal Access Token (classic)** with `repo` scope.

**How to get it**.

1. Go to [github.com](https://github.com) → **Settings** → **Developer settings**
   → **Personal access tokens** → **Tokens (classic)**
2. Click **Generate new token (classic)**
3. Enable the `repo` scope (full control of private repos)
4. Copy the token. It is shown only once

**Add to your `.env`**.

```
GITHUB_TOKEN=ghp_xxxxxxxxxxxxxxxxxxxxxxxxxxxx
```

---

## TWINE\_USERNAME + TWINE\_PASSWORD

A PyPI **API token** used to publish packages.

**How to get it**.

1. Go to [pypi.org](https://pypi.org) → **Account settings** → **API tokens**
2. Click **Add API token**
3. Choose the scope (`Entire account`, or limit to a specific project)
4. Copy the token. It is shown only once

**Add to your `.env`**.

```
TWINE_USERNAME=__token__
TWINE_PASSWORD=pypi-xxxxxxxxxxxxxxxxxxxxxxxxxxxx
```

{: .note }
`TWINE_USERNAME` is always the literal string `__token__`, not your PyPI username.

---

## Verify

Once the tokens are set, confirm they work.

```
splent check:github
splent check:pypi
```

---

## See also

- [`check:github`](/cli/check/github). Verify GitHub token and connectivity
- [`check:pypi`](/cli/check/pypi). Verify PyPI credentials
- [`feature:release`](/cli/feature/release). Requires both tokens
