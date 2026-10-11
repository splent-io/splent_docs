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

Validates the workspace `.env` and changes nothing. Run it when something about the environment feels off and you want the full report without starting a container.

---

## Example

```
make env-check
```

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

It exits `1` when a check fails and `0` otherwise, warnings included.

---

## What it checks

| Check | Severity | Meaning |
|-------|----------|---------|
| Duplicate variables | **fail** | A key is defined more than once. The last one wins. |
| Malformed lines | **fail** | A line that is not blank, a `#comment` or `KEY=value`. Leading spaces and an `export ` prefix are accepted. The key takes letters, digits and underscores only, so `DB HOST=db` and `KEY = value` are malformed. |
| Missing `.env` | **fail** | The workspace `.env` does not exist. The pre-flight only prints an info line for this, see [`make preflight`](/cli/manage/preflight). |
| Unreadable `.env` | **fail** | The file exists but cannot be read (`Cannot read <path>.`). |
| Stale `SPLENT_HOST_PROJECT_DIR` | warn | The host path does not match the real workspace folder. |
| Missing or wrong `WORKING_DIR` | warn | It must be `/workspace`. |
| Dangling `SPLENT_APP` | warn | It names a product folder that does not exist. |
| Drift from `.env.example` | warn | Keys missing from the template, or unknown to it. Keys added at runtime or by hand pass without a warning (`SPLENT_HOST_PROJECT_DIR`, `SPLENT_APP`, `SPLENT_ENV`, `GITHUB_USER`, `GITHUB_TOKEN`, `SPLENT_FORGE_KIND`, `DOCKERHUB_USERNAME`, `DOCKERHUB_PASSWORD`, `PYPI_USERNAME`, `PYPI_PASSWORD`). `SPLENT_MARKETPLACE_TOKEN` is reported, since it never belongs in `.env`. |

The pre-flight of [`make setup`](/cli/manage/setup) and [`make docker-up`](/cli/manage/docker-up) runs the same checks. Inside the container, [`splent check:env`](/cli/check/env) checks tool versions and credentials too, but it cannot see the host path.

## See also

- [`make fix-workdir`](/cli/manage/fix-workdir) and [`make fix-app`](/cli/manage/fix-app) fix what it flags.
- [`make fix-env`](/cli/manage/fix-env) repairs and then runs this check.
