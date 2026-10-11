---
layout: default
title: check:pypi
parent: Check
grand_parent: SPLENT CLI
permalink: /cli/check/pypi
nav_order: 2
---

# check:pypi
{: .no_toc }

Checks the PyPI credentials in `.env` with the same probe the [release gate](/cli/release#the-channel-gate) uses, so the two never disagree. It publishes nothing.

---

## Example

```
splent check:pypi
```

```
PyPI Credentials Check

[✔] TWINE_USERNAME = __token__
[✔] TWINE_PASSWORD = pypi****AbTA
[✔] Token format looks correct (pypi-...)

Contacting PyPI API...
[✔] Credentials valid (PyPI returned 400, expected for an empty upload)

PyPI credentials OK (PyPI).
```

## Options

| Option | Description |
|--------|-------------|
| `--test` | Check against TestPyPI instead of PyPI. |

---

## What it does

1. Reads `TWINE_USERNAME` (or `PYPI_USERNAME`) and `TWINE_PASSWORD` (or `PYPI_PASSWORD`), the credentials the release upload uses, and checks both are set.
2. Warns when the username is `__token__` and the password does not start with `pypi-`.
3. Sends an upload with no file to the PyPI upload endpoint and reads the answer.

| Answer | Meaning |
|--------|---------|
| `200` or `400` | The credentials are valid. `400` is the expected refusal of an upload with no file |
| `401` or `403` | The credentials are invalid or expired |
| `429` | PyPI is rate limiting the account. The credentials are not the problem |
| Anything else, another `2xx` included | No verdict, and the command fails |

The password is masked. Under 12 characters it prints as `****`, and longer it keeps at most its first and last four characters, never more than a quarter of it.

It names no project, so it says nothing about the [limit on creating new projects](/cli/release#pypi-new-project-limits). No probe can see that one.

## Requirements

| Variable | Description |
|----------|-------------|
| `TWINE_USERNAME` | `__token__` for an API token. `PYPI_USERNAME` works too. |
| `TWINE_PASSWORD` | The PyPI API token, starting with `pypi-`. `PYPI_PASSWORD` works too. |

Create a token at [pypi.org/manage/account/#api-tokens](https://pypi.org/manage/account/#api-tokens), or set both with [`splent env:set pypi`](/cli/env/set).
