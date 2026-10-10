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
| `SPLENT_FORGE_USER` + `SPLENT_FORGE_TOKEN` | `feature:release`, `product:release` (also to push the product image to the forge's container registry), `release:*`, `feature:versions`, `feature:upgrade`, `feature:search`, `check:forge`, and any clone of a private repository |
| `TWINE_USERNAME` + `TWINE_PASSWORD` | `feature:release`, `product:release`, `release:*`, `check:pypi` |

All tokens go in the **workspace `.env`**. The command ends with `The CLI reads .env on every run, nothing to reload.` and `(A variable exported in your shell takes precedence over .env.)`. Both are true, and the second one is the catch inside the CLI container. See [Reloading after an edit](#reloading-after-an-edit).

### Reloading after an edit

The CLI loads `.env` with `load_dotenv()` on every run. A variable the file defines and the process environment does not is picked up at once. A variable the shell already exports keeps its shell value; the file never overrides it.

When you enter the CLI container (`make cli`), its `.bashrc` exports every variable `.env` holds at that moment. It reads the file with python-dotenv, the CLI's own parser, instead of sourcing it, so values containing `$`, backticks or spaces arrive literally and nothing in `.env` is run. So, inside the container, a value you change afterwards (by hand, with [`env:set`](/cli/env/set) or following these instructions) stays stale in that shell until you run `source .env` there or open a new shell with `make cli`. A key that was not in the file when you entered needs no reload. On the host nothing exports `.env` for you, so editing the file is enough unless you exported the variable yourself.

[`env:show`](/cli/env/show) tells the two states apart. `loaded but differs` is a stale shell export; `not loaded` is a variable the shell never exported, which the CLI still reads from the file.

### What this command deliberately does not cover

| Credential | Where it comes from instead |
|------------|----------------------------|
| The SPLENT marketplace token | [`splent login`](/cli/marketplace/login), which stores it per registry in `.splent/credentials.json`. It never goes in `.env`, and it is only needed by [`spl:publish`](/cli/spl/publish). |
| A UVLHub API key | Nowhere. There is no longer one to obtain. The marketplace holds a single key for everybody, and reading a model needs no account at all. |
| `DOCKERHUB_USERNAME` / `DOCKERHUB_PASSWORD` | Set them in `.env` by hand. Only [`product:release`](/cli/product/release) and `release:resume` read them, and only for a product that lists `dockerhub` under `registries` or `mirrors` (see [Image registries](/cli/product/release#image-registries)). The forge's registry, the default, uses the forge token. |

---

## The forge token

SPLENT talks to whichever git forge the workspace is configured against,
[git.splent.io](https://git.splent.io) (Forgejo) unless `SPLENT_FORGE_HOST`
says otherwise. `splent tokens:setup` prints the instructions for the forge
your workspace uses, and the two cases are below.

The variable to set follows the host. On any forge other than `github.com`
it is `SPLENT_FORGE_TOKEN`. On `github.com` the CLI asks for `GITHUB_TOKEN`.
Either way the CLI reads `SPLENT_FORGE_TOKEN` first and falls back to
`GITHUB_TOKEN`, so an existing workspace keeps working while it migrates.

`SPLENT_FORGE_USER` is your username there (`GITHUB_USER` on github.com,
and read as a fallback everywhere), and [`check:forge`](/cli/check/github)
compares it with the owner of the token. Set it on every forge.
`check:forge` stops with `<variable> not set in .env` when it is missing.

The CLI never writes the token into a git URL. git receives it per command
as an HTTP header for the forge host, so it is not stored in `.git/config`
of cached features or editable checkouts. Checkouts cloned by older versions
may still carry it in their origin URL. This needs git 2.31 or newer,
because it relies on `GIT_CONFIG_COUNT`.

### git.splent.io (the default)

Only your username and the token need setting. The host, and SSH on port
2223, are the CLI's defaults.

**How to get it**.

1. Go to [git.splent.io](https://git.splent.io), then **Settings** then **Applications** then **Access Tokens**
2. Click **Generate new token**
3. Enable the scopes `write:repository` and `write:organization`, and `write:package` if you release products
4. Copy the token. It is shown only once

`write:package` lets [`product:release`](/cli/product/release#image-registries)
push the product image to the forge's container registry, where it goes
by default. When the registry rejects the token, the release gate blocks
the docker channel with the hint
`SPLENT_FORGE_TOKEN is invalid, expired or lacks the package scope.`
`splent tokens:setup` lists only the first two scopes.

**Add to your `.env`**.

```
SPLENT_FORGE_USER=your-username
SPLENT_FORGE_TOKEN=xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
```

### Another Forgejo or Gitea

Same token steps on that host, plus where it is.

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
| `SPLENT_FORGE_SSH_PORT` | `2223` on git.splent.io, `22` anywhere else |
| `SPLENT_FORGE_API` | `https://<host>/api/v1` (`https://api.github.com` for github.com) |
| `SPLENT_FORGE_KIND` | `github` for github.com, `forgejo` for anything else |
| `SPLENT_CLONE_TRANSPORT` | unset, clones try SSH and then HTTPS. `https` or `ssh` uses that one only |

{: .note }
`SPLENT_FORGE_SSH_PORT` is only needed when the forge serves git over SSH on a
port other than 22. Two Forgejo instances behind one public address cannot
share a port, because SSH carries no server name to route on.

{: .note }
`SPLENT_CLONE_TRANSPORT=https` is for a machine with no SSH key, a CI runner or
a server. Without it every clone there tries SSH twice and waits for it to fail
before it goes to HTTPS. The forge workflows of a product set it.

### github.com

Only when the workspace sets `SPLENT_FORGE_HOST=github.com`.

**How to get it**.

1. Go to [github.com](https://github.com), then **Settings** then **Developer settings**
   then **Personal access tokens** then **Tokens (classic)**
2. Click **Generate new token (classic)**
3. Enable the `repo` scope (full control of private repos)
4. Copy the token. It is shown only once

**Add to your `.env`**.

```
SPLENT_FORGE_HOST=github.com
GITHUB_USER=your-username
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
`PYPI_USERNAME` / `PYPI_PASSWORD` are accepted as alternatives.

A token scoped to one project can only upload that project. Releasing a
package that is not on PyPI yet creates the project, which needs an
account-wide token, and is subject to PyPI's
[new-project limits](/cli/release#pypi-new-project-limits).

---

## Verify

Once the tokens are set, confirm they work.

```
splent check:forge
splent check:pypi
```

---

## See also

- [`check:forge`](/cli/check/github). Verify the forge token and connectivity
- [`check:pypi`](/cli/check/pypi). Verify PyPI credentials
- [`feature:release`](/cli/feature/release). Requires both tokens
