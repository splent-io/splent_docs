---
layout: default
title: make env-check
parent: Manage
grand_parent: SPLENT CLI
permalink: /cli/manage/env-check
nav_order: 6
---

# make env-check
{: .no_toc }

Validate the workspace `.env` — read-only, changes nothing.

---

## Usage

```
make env-check
```

## What it checks

| Check | Severity | Meaning |
|-------|----------|---------|
| Duplicate variables | **fail** | The same key is defined more than once — the last one silently wins. |
| Malformed lines | **fail** | A line that is neither blank, a `#comment`, nor `KEY=value`. |
| Missing `.env` | **fail** | The workspace `.env` does not exist. |
| Stale `SPLENT_HOST_PROJECT_DIR` | warn | The host path doesn't match the real workspace folder. |
| Missing `WORKING_DIR` | warn | Should be `/workspace`. |
| Dangling `SPLENT_APP` | warn | Points to a product folder that doesn't exist. |
| Drift vs `.env.example` | warn | Keys missing from, or unknown to, the template. |

Exit code is `1` if any **fail** is found, `0` otherwise (warnings included).

## Example output

```
🩺 SPLENT .env check  (/home/.../splent_workspace/.env)

  [✖] Duplicate variable 'GITHUB_TOKEN' (lines 3,4) — last one silently wins.
  [✔] No malformed lines
  [⚠] SPLENT_HOST_PROJECT_DIR is stale (breaks product bind-mounts):
        in .env  : /old/path
        expected : /home/.../splent_workspace
      Repair it with: make fix-workdir
  [✔] SPLENT_APP unset (detached mode)

❌ .env has problems — resolve the items above.
```

## Relationship to the pre-flight

This is the **same** validation embedded in `scripts/preflight_cli.sh`, so every
[`make setup`](/cli/manage/setup) / [`make docker-up`](/cli/manage/docker-up)
already runs it. Call `make env-check` on its own when you want the full report
with its banner and summary, without starting anything.

{: .note }
> This is the host-side counterpart of [`splent check:env`](/cli/check/env),
> which runs *inside* the container and additionally checks tool versions and
> credentials. `env-check` can see and flag the host path; `check:env` cannot.

## Related

- [`make fix-workdir`](/cli/manage/fix-workdir) / [`make fix-app`](/cli/manage/fix-app) — fix what it flags.
- [`make fix-env`](/cli/manage/fix-env) — repair, then re-check in one step.
