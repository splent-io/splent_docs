---
layout: default
title: check:github
parent: Check
grand_parent: SPLENT CLI
permalink: /cli/check/github
nav_order: 1
---

# check:github
{: .no_toc }

Verify the forge credentials from the `.env` file.

---

## Usage

```
splent check:github
```

---

## Description

{: .note }
The command keeps the name `check:github` for compatibility, but it checks
whatever forge the workspace points at: [git.splent.io](https://git.splent.io)
by default, or the host in `SPLENT_FORGE_HOST` (`github.com` included).

Reads `GITHUB_USER` and the forge token (`SPLENT_FORGE_TOKEN`, falling back
to `GITHUB_TOKEN`) from the environment and does the following.

1. Checks both are present and non-empty.
2. Calls `GET /user` on the forge API to verify the token is valid.
3. Confirms the authenticated user matches `GITHUB_USER` (a mismatch is a
   warning, not a failure).
4. Displays the account's display name. On github.com it also shows the
   plan and the remaining API rate limit, which a Forgejo forge does not
   report.

The token is masked in the output, only its first and last four characters
are shown.

### Example output

On the default forge.

```
git.splent.io Credentials Check

[✔] GITHUB_USER = splent-dev
[✔] SPLENT_FORGE_TOKEN = 3f9a********************************0b1c

Contacting the git.splent.io API...
[✔] Authenticated as splent-dev
[✔] Name: Alex Rivera

Credentials for git.splent.io OK.
```

With `SPLENT_FORGE_HOST=github.com` the token is named `GITHUB_TOKEN`, and
two more lines appear after the name.

```
[✔] Plan: free
[✔] Rate limit: 4998/5000 remaining
```

A `401` means the token is invalid or expired. A `403` means it lacks the
`write:repository` scope (`repo` on github.com).

---

## Requirements

| Variable | Description |
|----------|-------------|
| `GITHUB_USER` | Your username on the forge. The name is historical, it is used for any forge. |
| `SPLENT_FORGE_TOKEN` | A forge access token. On git.splent.io (Forgejo) create it under Settings, Applications, Access Tokens, with the `write:repository` and `write:organization` scopes. On github.com, a classic token with `repo` scope. `GITHUB_TOKEN` is read when this is unset. |

Generate a token at [git.splent.io/user/settings/applications](https://git.splent.io/user/settings/applications),
or run [`splent tokens:setup`](/cli/tokens-setup) for step by step instructions.
