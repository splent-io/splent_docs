---
layout: default
title: check:forge
parent: Check
grand_parent: SPLENT CLI
permalink: /cli/check/github
nav_order: 1
---

# check:forge
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`check:forge` tests your user and token against the API of every host your features live on. Run it before a release, or when a command answers 401 or 403.

```bash
splent check:forge
```

```
git.splent.io Credentials Check

[✔] SPLENT_FORGE_USER = splent-dev
[✔] SPLENT_FORGE_TOKEN = 3f9a****0b1c

Contacting git.splent.io...
[✔] Authenticated as splent-dev
[✔] Name: Alex Rivera
   Publishing releases needs the 'write:repository' scope.

Credentials for git.splent.io OK.

github.com Credentials Check

[⚠] GITHUB_TOKEN not set, github.com is read anonymously
   Set it to read private repositories on GitHub.
```

| Host | Missing token |
|------|---------------|
| The default one, [git.splent.io](https://git.splent.io) | Failure |
| Any other host a feature of the selected product comes from, which is only read | Warning. Public repositories need no token |

Every failure exits 1. GitHub also reports a plan and a rate limit.

```
[✔] Plan: free
[✔] Rate limit: 4998/5000 remaining
```

---

## Fixing a failed check

| Line | What to do |
|------|------------|
| `SPLENT_FORGE_USER not set in .env` or `SPLENT_FORGE_TOKEN not set in .env` | Set them with [`env:set forge`](/cli/env/set) |
| `Token invalid or expired (401 Unauthorized)` | Create a new token |
| `Token lacks required permissions (403 Forbidden)` | Give the token the scope the line names, see [Tokens setup](/cli/env/tokens) |
| `Token belongs to '<login>', but <variable> is '<user>'` | A warning. Fix the user or use your own token |
| `No usable answer from <api>, network error: <reason>` | The host could not be reached. Check your connection and the name of the host |
| `No usable answer from <api>, ...` with any other reason | That address is not a forge. Check the name of the host, and its details in [`[tool.splent.forges]`](/foundations/feature-sources) |
| `SPLENT_FORGE_HOST makes <host> the host of everything...` | A warning. Take that variable out of `.env`, [it is not needed](/foundations/feature-sources) |

[`splent env:tokens`](/cli/env/tokens) explains how to get a token.

---

## Reference

Each host reads its own variables. `SPLENT_TOKEN_<host>` and `SPLENT_USER_<host>` work on any host, with dots and dashes turned into underscores.

| Host | User | Token |
|------|------|-------|
| The default host | `SPLENT_FORGE_USER` | `SPLENT_FORGE_TOKEN` |
| github.com | `GITHUB_USER` | `GITHUB_TOKEN`, or `GH_TOKEN` |
| gitlab.com | `GITLAB_USER` | `GITLAB_TOKEN` |
| Any other, such as codeberg.org | `SPLENT_USER_codeberg_org` | `SPLENT_TOKEN_codeberg_org` |

| Host kind | Scope to publish releases |
|-----------|---------------------------|
| Forgejo and Gitea, git.splent.io included | `write:repository` |
| GitHub | `repo` |
| GitLab | `api` |

A token goes only to its own host and never follows a redirect to another one. It prints masked, as `****` under 12 characters and otherwise with at most its first and last four characters, never more than a quarter of it.

[`splent doctor`](/cli/doctor) runs this check in its Credentials section.
