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

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`check:pypi` checks the PyPI credentials in your workspace `.env`, with the same probe as the [release gate](/cli/release#the-channel-gate). It publishes nothing.

```bash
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

`splent check:pypi --test` checks against TestPyPI. [`splent doctor`](/cli/doctor) runs the check in its Credentials section.

---

## Reading the answer

| Answer | Meaning |
|--------|---------|
| `200` or `400` | The credentials are valid. `400` is the expected refusal of an empty upload |
| `401` or `403` | The credentials are invalid or expired. Create a new token |
| `429` | PyPI is rate limiting the account. Uploads fail until the limit clears |
| Anything else, another `2xx` included | No verdict. The command fails, as a release would |

Every failure exits 1. A username of `__token__` with a password that does not start with `pypi-` is a warning.

It cannot see the [limit on creating new projects](/cli/release#pypi-new-project-limits).

---

## Reference

| Variable | Description |
|----------|-------------|
| `TWINE_USERNAME` | `__token__` for an API token. `PYPI_USERNAME` is read when it is unset |
| `TWINE_PASSWORD` | The PyPI API token, starting with `pypi-`. `PYPI_PASSWORD` is read when it is unset |

Create a token at [pypi.org/manage/account/#api-tokens](https://pypi.org/manage/account/#api-tokens) and store it with [`splent env:set pypi`](/cli/env/set). The password prints masked, as `****` under 12 characters and otherwise with at most its first and last four characters.
