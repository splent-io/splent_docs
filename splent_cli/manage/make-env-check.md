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

Validate the workspace `.env`. Read-only, changes nothing.

---

## Usage

```
make env-check
```

## What it checks

| Check | Severity | Meaning |
|-------|----------|---------|
| Duplicate variables | **fail** | The same key is defined more than once. The last one silently wins. |
| Malformed lines | **fail** | A line that is neither blank, a `#comment`, nor `KEY=value`. Leading spaces and an `export ` prefix are accepted. The key must be letters, digits and underscores, so `DB HOST=db` is malformed, and so is `KEY = value` with spaces around `=` (write `KEY=value`). The hint reads `Each entry must be a comment (#…), blank, or KEY=value with no spaces around =.` |
| Missing `.env` | **fail** | The workspace `.env` does not exist. (Inside the pre-flight this is only an info line, see [`make preflight`](/cli/manage/preflight).) |
| Unreadable `.env` | **fail** | The file exists but cannot be read. The message is `Cannot read <path>.` |
| Stale `SPLENT_HOST_PROJECT_DIR` | warn | The host path doesn't match the real workspace folder. |
| Missing or wrong `WORKING_DIR` | warn | Should be `/workspace`. |
| Dangling `SPLENT_APP` | warn | Points to a product folder that doesn't exist. |
| Drift vs `.env.example` | warn | Keys missing from, or unknown to, the template. The missing keys are listed comma and space separated. Keys added at runtime or by hand are accepted without a warning (`SPLENT_HOST_PROJECT_DIR`, `SPLENT_APP`, `SPLENT_ENV`, `GITHUB_USER`, `GITHUB_TOKEN`, `SPLENT_FORGE_KIND`, `DOCKERHUB_USERNAME`, `DOCKERHUB_PASSWORD`, `PYPI_USERNAME` and `PYPI_PASSWORD`). `SPLENT_MARKETPLACE_TOKEN` is still reported, because it never belongs in `.env`. |

Exit code is `1` if any **fail** is found, `0` otherwise (warnings included).

## Example output

```
🩺 SPLENT .env check  (/home/.../splent_workspace/.env)

  [✖] Duplicate variable 'SPLENT_FORGE_TOKEN' (lines 18, 19) — last one silently wins.
      Remove the redundant line(s); keep a single definition per key.
  [✔] No malformed lines
  [⚠] SPLENT_HOST_PROJECT_DIR is stale (breaks product bind-mounts):
        in .env  : /old/path
        expected : /home/.../splent_workspace
      Repair it with: make fix-workdir
  [✔] WORKING_DIR = /workspace
  [✔] SPLENT_APP unset (detached mode)
  [✔] No drift versus .env.example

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

- [`make fix-workdir`](/cli/manage/fix-workdir) / [`make fix-app`](/cli/manage/fix-app). Fix what it flags.
- [`make fix-env`](/cli/manage/fix-env). Repair, then re-check in one step.
