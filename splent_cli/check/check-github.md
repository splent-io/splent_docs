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
whatever forge the workspace points at. On a self-hosted Forgejo it reads
`SPLENT_FORGE_TOKEN` and calls that host, not github.com.

Reads `GITHUB_USER` and `SPLENT_FORGE_TOKEN` from the environment and does the following.

1. Checks both variables are present and non-empty.
2. Calls `GET /user` on the forge API to verify the token is valid.
3. Confirms the authenticated user matches `GITHUB_USER`.
4. Displays account name, plan, and remaining API rate limit.

The token is masked in the output (`ghp_****...****`).

### Example output

```
🐙 GitHub Credentials Check

[✔] GITHUB_USER = splent-dev
[✔] GITHUB_TOKEN = ghp_****...****0b

Contacting GitHub API...
[✔] Authenticated as splent-dev
[✔] Name: Alex Rivera
[✔] Plan: free
[✔] Rate limit: 4998/5000 remaining

✅ GitHub credentials OK.
```

---

## Requirements

| Variable | Description |
|----------|-------------|
| `GITHUB_USER` | Your GitHub username. |
| `SPLENT_FORGE_TOKEN` | A personal access token (classic) with `repo` scope. |

Generate a token at [github.com/settings/tokens](https://git.splent.io/user/settings/applications)
