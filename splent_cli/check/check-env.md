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

`check:env` checks the workspace environment variables and the versions of Python, the CLI and the framework.

```bash
splent check:env
```

```
  [✔] Python 3.13.18
  [✔] WORKING_DIR = /workspace
  [✔] .env file found
  [✔] SPLENT_APP = my_first_app
  [✔] SPLENT_ENV = dev
  [✔] CLI 1.63.1 / Framework 1.33.0, compatible
  [✔] SPLENT_FORGE_TOKEN set (git.splent.io)
  [⚠] PyPI token not set (set it with splent env:set pypi)
```

It exits 1 on a failure. Warnings alone exit 0. [`splent doctor`](/cli/doctor) runs it in its Environment section.

---

## What it checks

| Check | Passes when | Otherwise | Fix |
|-------|-------------|-----------|-----|
| Python | Always, and shows the version | | |
| `WORKING_DIR` | Set | Warning, the current folder is used | |
| `.env` | Found in the workspace | Warning | |
| `SPLENT_APP` | Set, and the folder exists | Failure | [`product:select`](/cli/product/select) |
| `SPLENT_ENV` | Set | Warning, `dev` is assumed | |
| CLI and framework | Both installed, same major version | Failure | Install matching versions |
| Forge token, one line per host | The token of that host is set | Warning | [`env:set`](/cli/env/set) |
| PyPI token | `TWINE_PASSWORD` set, or `PYPI_PASSWORD` | Warning | [`env:set`](/cli/env/set) |

There is one token line for the default host and one for every other host a feature of the product comes from, such as `GITHUB_TOKEN not set (github.com)`.

For an editable install the version is the one in its checkout's `pyproject.toml`, as in [`splent version`](/cli/version). To test the tokens themselves, run [`check:forge`](/cli/check/github) and [`check:pypi`](/cli/check/pypi).
