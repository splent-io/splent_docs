---
layout: default
title: tokens:setup
parent: SPLENT CLI
permalink: /cli/tokens-setup
nav_order: 24
---

# tokens:setup
{: .no_toc }

Prints how to get and configure the forge and PyPI tokens that releasing and the checks need. The instructions follow the forge your workspace is configured for. This page also covers the settings the command does not print.
{: .fs-4 .fw-300 }

---

## Example

```
splent tokens:setup
```

It takes no arguments or options.

| Token | Used by |
|-------|---------|
| `SPLENT_FORGE_USER` + `SPLENT_FORGE_TOKEN` | `feature:release`, `product:release` (also to push the product image to the forge's container registry), `release:*`, `feature:versions`, `feature:upgrade`, `feature:search`, `check:forge`, and any clone of a private repository |
| `TWINE_USERNAME` + `TWINE_PASSWORD` | `feature:release`, `product:release`, `release:*`, `check:pypi` |

Every token goes in the workspace `.env`. Check them afterwards.

```
splent check:forge
splent check:pypi
```

---

## Reloading after an edit
{: #reloading-after-an-edit }

The command ends with `The CLI reads .env on every run, nothing to reload.` and `(A variable exported in your shell takes precedence over .env.)`. Both are true, and the second is the catch inside the CLI container.

- The CLI loads `.env` with `load_dotenv()` on every run. A variable the shell does not export is picked up at once. A variable the shell exports keeps its shell value.
- `make cli` exports every variable `.env` holds when you enter the container. It parses the file with python-dotenv instead of sourcing it, so `$`, backticks and spaces arrive literally and nothing in `.env` runs.
- So inside the container, a value you change afterwards, by hand or with [`env:set`](/cli/env/set), stays stale in that shell until you run `source .env` or open a new shell with `make cli`. A key that was not in the file when you entered needs no reload.
- On the host nothing exports `.env`, so editing the file is enough unless you exported the variable yourself.

[`env:show`](/cli/env/show) tells the two states apart. `loaded but differs` is a stale shell export. `not loaded` is a variable the shell never exported, which the CLI still reads from the file.

---

## The forge token
{: #the-forge-token }

The CLI talks to [git.splent.io](https://git.splent.io) (Forgejo) unless `SPLENT_FORGE_HOST` names another forge.

- The token variable is `SPLENT_FORGE_TOKEN`. On `github.com` the CLI asks for `GITHUB_TOKEN`. Either way it reads `SPLENT_FORGE_TOKEN` first and falls back to `GITHUB_TOKEN`.
- `SPLENT_FORGE_USER` is your username on the forge (`GITHUB_USER` on github.com, read as a fallback everywhere). Set it on every forge. [`check:forge`](/cli/check/github) compares it with the token's owner and stops with `<variable> not set in .env` when it is missing.
- The CLI never writes the token into a git URL. git gets it per command as an HTTP header for the forge host, so it is not stored in the `.git/config` of cached features or checkouts. This needs git 2.31 or later, since it relies on `GIT_CONFIG_COUNT`.

### git.splent.io (the default)

The host and SSH on port 2223 are defaults, so you set only your username and the token.

1. Go to [git.splent.io](https://git.splent.io), then **Settings**, **Applications**, **Access Tokens**.
2. Click **Generate new token**.
3. Enable `write:repository` and `write:organization`, and `write:package` if you release products.
4. Copy the token. It is shown only once.

```
SPLENT_FORGE_USER=your-username
SPLENT_FORGE_TOKEN=xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
```

`write:package` lets [`product:release`](/cli/product/release#image-registries) push the product image to the forge's container registry, its default. Without it the release gate blocks the docker channel with `SPLENT_FORGE_TOKEN is invalid, expired or lacks the package scope.`

### Another Forgejo or Gitea

The same token steps on that host, plus where it is.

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
| `SPLENT_FORGE_SSH_PORT` | `2223` on git.splent.io, `22` anywhere else. Two Forgejo instances behind one public address need different ports, since SSH carries no server name |
| `SPLENT_FORGE_API` | `https://<host>/api/v1` (`https://api.github.com` for github.com) |
| `SPLENT_FORGE_KIND` | `github` for github.com, `forgejo` for anything else |
| `SPLENT_CLONE_TRANSPORT` | Unset, clones try SSH and then HTTPS. `https` or `ssh` uses only that one. Set `https` on a machine with no SSH key, such as a CI runner or a server, so clones do not wait for SSH to fail twice. The forge workflows of a product set it |

### github.com

Only when the workspace sets `SPLENT_FORGE_HOST=github.com`.

1. Go to [github.com](https://github.com), then **Settings**, **Developer settings**, **Personal access tokens**, **Tokens (classic)**.
2. Click **Generate new token (classic)**.
3. Enable the `repo` scope.
4. Copy the token. It is shown only once.

```
SPLENT_FORGE_HOST=github.com
GITHUB_USER=your-username
GITHUB_TOKEN=ghp_xxxxxxxxxxxxxxxxxxxxxxxxxxxx
```

---

## TWINE\_USERNAME + TWINE\_PASSWORD

A PyPI API token to publish packages.

1. Go to [pypi.org](https://pypi.org), then **Account settings**, **API tokens**.
2. Click **Add API token**.
3. Choose the scope, `Entire account` or one project.
4. Copy the token. It is shown only once.

```
TWINE_USERNAME=__token__
TWINE_PASSWORD=pypi-xxxxxxxxxxxxxxxxxxxxxxxxxxxx
```

`TWINE_USERNAME` is always the literal `__token__`. `PYPI_USERNAME` and `PYPI_PASSWORD` are accepted instead.

A project-scoped token uploads only that project. Releasing a package that is not on PyPI yet creates the project, which needs an account-wide token and is subject to PyPI's [new-project limits](/cli/release#pypi-new-project-limits).

---

## Credentials this command does not cover

| Credential | Where it comes from |
|------------|---------------------|
| The SPLENT marketplace token | [`splent login`](/cli/marketplace/login), which stores it per registry in `.splent/credentials.json`, never in `.env`. Only [`spl:publish`](/cli/spl/publish) needs it |
| A UVLHub API key | None. The marketplace holds one key for everybody, so you never generate your own, and reading a model needs no account |
| `DOCKERHUB_USERNAME`, `DOCKERHUB_PASSWORD` | Set them in `.env` by hand. Only [`product:release`](/cli/product/release) and `release:resume` read them, for a product that lists `dockerhub` under `registries` or `mirrors` (see [Image registries](/cli/product/release#image-registries)). The forge's registry, the default, uses the forge token |

## See also

- [`check:forge`](/cli/check/github) checks the forge token and connectivity.
- [`check:pypi`](/cli/check/pypi) checks the PyPI credentials.
