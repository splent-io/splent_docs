---
layout: default
title: Features from any forge
parent: Foundations
permalink: /foundations/feature-sources
nav_order: 14
---

# Features from any forge
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

A product can mix features from GitHub, GitLab, Gitea, Forgejo or any other git host. Each reference names the host it comes from, and the CLI clones, upgrades and releases each feature there.

```toml
[tool.splent]
features = [
    "splent-io/splent_feature_accounts@v1.2.0",
    "github.com/drorganvidez/splent_feature_notes@v0.2.0",
    "gitlab.com/acme/splent_feature_billing@v1.0.0",
    "git.lab.example/lab/splent_feature_wiki",
]
```

---

## Writing a reference

| Reference | Comes from |
|-----------|------------|
| `github.com/acme/splent_feature_x@v1.0.0` | github.com |
| `git.example.org:3000/acme/splent_feature_x` | git.example.org, port 3000 |
| `acme/splent_feature_x@v1.0.0` | The product's default forge |
| `splent_feature_x@v1.0.0` | The default forge, namespace `splent-io` |

With three parts, the first one is the host. A host has a dot or a port, or is `localhost`. A reference without `@version` is [editable](/foundations/editable-and-pinned).

When you leave the host out of a command, SPLENT looks for the feature in the marketplace and writes its host in `pyproject.toml`. If two hosts have one with that name, it asks you to write the host.

Every command that takes a feature takes the long form too. Upgrading or pinning a feature keeps its host.

```bash
splent feature:add github.com/drorganvidez/splent_feature_notes@v0.2.0
```

{: .note }
GitLab subgroups (`gitlab.com/group/subgroup/repo`) are not supported. A namespace is one level, as on GitHub and Gitea.

### The default forge

A reference without a host comes from `git.splent.io`. A product changes it for all its short references.

```toml
[tool.splent]
forge = "github.com"
features = ["acme/splent_feature_x@v1.0.0"]
```

There is no host for the whole workspace. Its products and features can live on different ones.

{: .note }
> `SPLENT_FORGE_HOST` did that before. It is still read, and [`check:forge`](/cli/check/github) says when a workspace has it. Take it out of `.env`, with `SPLENT_FORGE_SSH_HOST`, `SPLENT_FORGE_SSH_PORT`, `SPLENT_FORGE_API` and `SPLENT_FORGE_KIND`. The details of a host go in `[tool.splent.forges]`.

---

## A fork of a feature
{: #forks }

A reference names the organization that keeps the repository. The code inside a fork keeps the package of the original.

| | Original | Fork |
|-|----------|------|
| Reference | `splent-io/splent_feature_notes@v1.2.7` | `github.com/my-team/splent_feature_notes@v1.2.8` |
| Code | `src/splent_io/splent_feature_notes/` | The same |
| Import | `splent_io.splent_feature_notes` | The same |

SPLENT reads the package from the code, so the features that import it do not change. A product declares the original or the fork, never both.

PyPI has one package for each name, and it is the original's. A fork is installed from its git tag, unless it is published under [a PyPI name of its own](/cli/feature/release#a-pypi-name-of-your-own).

It needs `splent_framework` 1.47.0 and `splent_cli` 1.90.0.

---

## Hosts that need more detail

The host name is enough for github.com, gitlab.com, and for a Gitea or Forgejo server with SSH on port 22. When a server needs more, describe its connection under `[tool.splent.forges]`, keyed by host.

```toml
[tool.splent.forges."git.lab.example"]
kind = "gitea"
ssh_port = 2222
```

| Key | Default |
|-----|---------|
| `kind` | `github` for github.com, `gitlab` for gitlab.com and hosts starting with `gitlab.`, otherwise `forgejo`. `gitea` means the same as `forgejo` |
| `ssh_host` | The host |
| `ssh_port` | `22` |
| `api` | `https://api.github.com`, `https://<host>/api/v4` for GitLab, `https://<host>/api/v1` for Gitea and Forgejo |
| `token_env` | `SPLENT_TOKEN_<host>` |
| `user_env` | `SPLENT_USER_<host>` |
| `registry` | Where the host keeps container images. `ghcr.io` for github.com, `registry.<host>` for GitLab, the host itself for Gitea and Forgejo |

[`check:features`](/cli/check/features) reports a table it cannot use, a reference it cannot read, and a feature declared from two different hosts.

---

## Tokens for each host

Public repositories need no token. For private ones, and to release, give each host its own token in the workspace `.env`. In the variable's name, dots and colons become `_` and dashes become `__`, so `git.lab-x.org` reads `SPLENT_TOKEN_git_lab__x_org`.

```
SPLENT_TOKEN_github_com=ghp_xxxxxxxxxxxxxxxxxxxxxxxx
SPLENT_TOKEN_gitlab_com=glpat-xxxxxxxxxxxxxxxxxxxx
SPLENT_TOKEN_git_lab_example=xxxxxxxxxxxxxxxxxxxxxxxx
```

`GITHUB_TOKEN` or `GH_TOKEN` work for github.com and `GITLAB_TOKEN` for gitlab.com. git.splent.io reads `SPLENT_FORGE_TOKEN`.

Each token goes to its own host and nowhere else. A host without a token falls back to your SSH key or to git's own credential helper.
