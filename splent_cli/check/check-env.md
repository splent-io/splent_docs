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

Checks the workspace environment variables and the versions of Python, the CLI and the framework. [`splent doctor`](/cli/doctor) runs it in its Environment section.

---

## Example

```
splent check:env
```

```
  [✔] SPLENT_FORGE_TOKEN set (git.splent.io)
  [⚠] PyPI token not set (set it with splent env:set pypi)
```

Only failures make it exit non zero. Warnings do not.

---

## What it checks

| Check | Pass | Fail or warn |
|-------|------|--------------|
| Python version | Shows the version | n/a |
| `WORKING_DIR` | Set | Warn, not set |
| `.env` file | Exists in the workspace | Warn, not found |
| `SPLENT_APP` | Set, and the directory exists | Fail, not set or missing |
| `SPLENT_ENV` | Set | Warn, not set (dev is assumed) |
| CLI and framework | Installed, same major version. An editable install reports its checkout's `pyproject.toml`, as [`splent version`](/cli/version) does | Fail, mismatch or missing |
| Forge token | `SPLENT_FORGE_TOKEN` (or `GITHUB_TOKEN`) set | Warn, not set |
| PyPI token | `TWINE_PASSWORD` (or `PYPI_PASSWORD`) set | Warn, not set |

The forge token line names the variable and host of the configured forge, `SPLENT_FORGE_TOKEN` for git.splent.io and `GITHUB_TOKEN` with `SPLENT_FORGE_HOST=github.com`. A PyPI token that is set reads `[✔] PyPI token set (TWINE_PASSWORD)`. [`env:set pypi`](/cli/env/set) writes the same variables this check, [`check:pypi`](/cli/check/pypi) and the release pipeline read.
