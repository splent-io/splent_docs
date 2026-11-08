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

## Introduction

`check:forge` checks that the user and token of every host your features live on work against that host's API. Run it before a release, or when a command that talks to a host answers 401 or 403.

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

It checks the default host first, [git.splent.io](https://git.splent.io) or the host in `SPLENT_FORGE_HOST`, then every other host a feature of the selected product comes from, once each. `check:github` is a hidden alias.

---

## The default host and the others

The default host is where you publish, so it needs a user and a token. Any other host is only read, and a public repository reads without a token, so a missing token there is a warning, not a failure. With a token it is checked like the default one.

GitHub also reports a plan and a rate limit, shown after the name.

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
| `Token lacks required permissions (403 Forbidden)` | Give the token the scope the line names, see [Tokens setup](/cli/tokens-setup) |
| `Token belongs to '<login>', but <variable> is '<user>'` | A warning. Fix the user or use your own token |
| `No usable answer from <api>, network error: <reason>` | The host could not be reached. Check your connection and `SPLENT_FORGE_HOST` |
| `No usable answer from <api>, ...` with any other reason | `SPLENT_FORGE_HOST`, or `SPLENT_FORGE_API` when set, points at something that is not a forge |

Every failure exits 1. [`splent tokens:setup`](/cli/tokens-setup) explains how to get a token step by step.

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

It calls the user endpoint of each host's API. A token goes only to its own host and never follows a redirect to another one. It prints masked, as `****` under 12 characters and otherwise with at most its first and last four characters, never more than a quarter of it.

[`splent doctor`](/cli/doctor) runs it in its Credentials section.
