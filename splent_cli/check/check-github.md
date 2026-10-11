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

Checks the forge credentials in `.env` against the forge's API. It checks the forge the workspace points at, [git.splent.io](https://git.splent.io) by default or the host in `SPLENT_FORGE_HOST`, `github.com` included. `check:github` is a hidden alias.

---

## Example

```
splent check:forge
```

```
git.splent.io Credentials Check

[✔] SPLENT_FORGE_USER = splent-dev
[✔] SPLENT_FORGE_TOKEN = 3f9a****0b1c

Contacting the git.splent.io API...
[✔] Authenticated as splent-dev
[✔] Name: Alex Rivera

Credentials for git.splent.io OK.
```

With `SPLENT_FORGE_HOST=github.com` the variables are `GITHUB_USER` and `GITHUB_TOKEN`, and two more lines follow the name.

```
[✔] Plan: free
[✔] Rate limit: 4998/5000 remaining
```

---

## What it does

1. Reads the user (`SPLENT_FORGE_USER`, else `GITHUB_USER`) and the token (`SPLENT_FORGE_TOKEN`, else `GITHUB_TOKEN`) and checks both are set.
2. Calls `GET /user` on the forge API to check the token.
3. Compares the authenticated user with the configured one. A mismatch is a warning.
4. Shows the account's display name, plus the plan and rate limit on github.com.

The token is masked. Under 12 characters it prints as `****`, and longer it keeps at most its first and last four characters, never more than a quarter of it. It is sent only to the forge and never follows a redirect to another host.

## Errors

| Answer | Meaning |
|--------|---------|
| `401` | The token is invalid or expired |
| `403` | The token lacks `write:repository` (`repo` on github.com) |
| Not a JSON document, not a user record, or a network error | `SPLENT_FORGE_HOST` or `SPLENT_FORGE_API` probably points at something that is not a forge. Exit 1 |

```
[✖] No usable answer from https://git.splent.io/api/v1/user, the answer is not a JSON document
   Check SPLENT_FORGE_HOST (and SPLENT_FORGE_API if set) in .env.
```

## Requirements

| Variable | Description |
|----------|-------------|
| `SPLENT_FORGE_USER` | Your username on the forge. `GITHUB_USER` is read when it is unset. |
| `SPLENT_FORGE_TOKEN` | A forge access token. On git.splent.io create it under Settings, Applications, Access Tokens, with the `write:repository` and `write:organization` scopes. On github.com, a classic token with `repo` scope. `GITHUB_TOKEN` is read when it is unset. |

Create a token at [git.splent.io/user/settings/applications](https://git.splent.io/user/settings/applications), or run [`splent tokens:setup`](/cli/tokens-setup) for step by step instructions.
