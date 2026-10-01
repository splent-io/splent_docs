---
layout: default
title: check:env
parent: Check
grand_parent: SPLENT CLI
permalink: /cli/check/env
nav_order: 4
---

# check:env
{: .no_toc }

Validate workspace environment variables and tool versions.

---

## Usage

```
splent check:env
```

## What it checks

| Check | Pass | Fail/Warn |
|-------|------|-----------|
| Python version | Displays version | n/a |
| `WORKING_DIR` | Set | Warn (not set) |
| `.env` file | Exists in workspace | Warn (not found) |
| `SPLENT_APP` | Set and directory exists | Fail (not set or missing) |
| `SPLENT_ENV` | Set | Warn (not set; defaults to dev) |
| CLI / Framework | Installed, major versions match | Fail (mismatch or missing) |
| Forge token | `SPLENT_FORGE_TOKEN` (or `GITHUB_TOKEN`) set | Warn (not set) |
| PyPI token | `TWINE_PASSWORD` or `PYPI_TOKEN` set | Warn (not set) |

The forge token line names the variable and the host of the configured
forge, so a git.splent.io workspace is asked for `SPLENT_FORGE_TOKEN`
and a `SPLENT_FORGE_HOST=github.com` one for `GITHUB_TOKEN`.

```
  [✔] SPLENT_FORGE_TOKEN set (git.splent.io)
  [⚠] PyPI token not set
```

Only failures make the command exit non zero, warnings do not.

Also part of [`splent doctor`](/cli/doctor) (phase 2).
