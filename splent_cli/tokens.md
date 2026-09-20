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
| `GITHUB_USER` + the forge token | `feature:release`, `feature:clone`, `feature:versions`, `feature:upgrade`, `feature:search`, `feature:install`, `check:github` |
| `TWINE_USERNAME` + `TWINE_PASSWORD` | `feature:release`, `check:pypi` |

All tokens go in the **workspace `.env`** (loaded by the CLI container at startup).

### What this command deliberately does not cover

| Credential | Where it comes from instead |
|------------|----------------------------|
| The SPLENT marketplace token | [`splent login`](/cli/marketplace/login), which stores it per registry in `.splent/credentials.json`. It never goes in `.env`, and it is only needed by [`spl:publish`](/cli/spl/publish). |
| A UVLHub API key | Nowhere. There is no longer one to obtain. The marketplace holds a single key for everybody, and reading a model needs no account at all. |
| `DOCKERHUB_USERNAME` / `DOCKERHUB_PASSWORD` | Set them in `.env` by hand. [`product:release`](/cli/product/release) is the only command that publishes an image. |

---

## The forge token

SPLENT talks to whichever git forge the workspace is configured against, so the
variable you set depends on that forge. `splent tokens:setup` prints the right
instructions for your workspace, and the two cases are below.

The variable name follows the host. On `github.com` it stays `GITHUB_TOKEN`, as
it always was. On any other forge it is `SPLENT_FORGE_TOKEN`.

### Self-hosted Forgejo

This is what the splent workspace uses, against `git.splent.io`.

**How to get it**.

1. Go to your forge, then **Settings** then **Applications** then **Access Tokens**
2. Click **Generate new token**
3. Enable the scopes `write:repository` and `write:organization`
4. Copy the token. It is shown only once

**Add to your `.env`**.

```
SPLENT_FORGE_HOST=git.splent.io
SPLENT_FORGE_SSH_PORT=2223
SPLENT_FORGE_TOKEN=xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
```

{: .note }
`SPLENT_FORGE_SSH_PORT` is only needed when the forge serves git over SSH on a
port other than 22. Two Forgejo instances behind one public address cannot
share a port, because SSH carries no server name to route on.

### GitHub

Still the default when `SPLENT_FORGE_HOST` is unset.

**How to get it**.

1. Go to [github.com](https://github.com), then **Settings** then **Developer settings**
   then **Personal access tokens** then **Tokens (classic)**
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
