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

Verify the forge credentials from the `.env` file.

---

## Usage

```
splent check:forge
```

---

## Description

{: .note }
It checks whatever forge the workspace points at, [git.splent.io](https://git.splent.io)
by default, or the host in `SPLENT_FORGE_HOST` (`github.com` included). Its
old name, `check:github`, still works as a hidden alias.

Reads the forge user (`SPLENT_FORGE_USER`, falling back to `GITHUB_USER`)
and the forge token (`SPLENT_FORGE_TOKEN`, falling back to `GITHUB_TOKEN`)
from the environment and does the following.

1. Checks both are present and non-empty.
2. Calls `GET /user` on the forge API to verify the token is valid.
3. Confirms the authenticated user matches the forge user (a mismatch is a
   warning, not a failure).
4. Displays the account's display name. On github.com it also shows the
   plan and the remaining API rate limit, which a Forgejo forge does not
   report.

The token is masked. Shorter than 12 characters it prints as `****`.
Longer, it keeps at most its first and last four characters, never more than
a quarter of it, with `****` in between. The token is sent only to the forge
and never follows a redirect to another host.

### Example output

On the default forge.

```
git.splent.io Credentials Check

[✔] SPLENT_FORGE_USER = splent-dev
[✔] SPLENT_FORGE_TOKEN = 3f9a****0b1c

Contacting the git.splent.io API...
[✔] Authenticated as splent-dev
[✔] Name: Alex Rivera

Credentials for git.splent.io OK.
```

With `SPLENT_FORGE_HOST=github.com` the variables are named `GITHUB_USER`
and `GITHUB_TOKEN`, and two more lines appear after the name.

```
[✔] Plan: free
[✔] Rate limit: 4998/5000 remaining
```

A `401` means the token is invalid or expired. A `403` means it lacks the
`write:repository` scope (`repo` on github.com).

When the API answer cannot be read, the command names the reason and exits 1.

```
[✖] No usable answer from https://git.splent.io/api/v1/user, the answer is not a JSON document
   Check SPLENT_FORGE_HOST (and SPLENT_FORGE_API if set) in .env.
```

The other reasons are `the answer is not a user record` and
`network error: <reason>`. This usually means `SPLENT_FORGE_HOST` or
`SPLENT_FORGE_API` points at something that is not a forge.

---

## Requirements

| Variable | Description |
|----------|-------------|
| `SPLENT_FORGE_USER` | Your username on the forge. `GITHUB_USER` is read when this is unset. |
| `SPLENT_FORGE_TOKEN` | A forge access token. On git.splent.io (Forgejo) create it under Settings, Applications, Access Tokens, with the `write:repository` and `write:organization` scopes. On github.com, a classic token with `repo` scope. `GITHUB_TOKEN` is read when this is unset. |

Generate a token at [git.splent.io/user/settings/applications](https://git.splent.io/user/settings/applications),
or run [`splent tokens:setup`](/cli/tokens-setup) for step by step instructions.
