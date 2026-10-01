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

Verify PyPI credentials from the `.env` file.

---

## Usage

```
splent check:pypi [--test]
```

### Examples

Check against PyPI (default).

```
splent check:pypi
```

Check against TestPyPI.

```
splent check:pypi --test
```

---

## Options

| Option | Description |
|--------|-------------|
| `--test` | Verify against TestPyPI instead of PyPI. |

---

## Description

Reads the same credentials the release upload uses, `TWINE_USERNAME` (or
`PYPI_USERNAME`) and `TWINE_PASSWORD` (or `PYPI_PASSWORD`), and does the
following.

1. Checks both are present.
2. Checks the token format. A password that does not start with `pypi-`
   when the username is `__token__` is a warning.
3. Sends an upload with no file to the PyPI upload endpoint, the same probe
   the [release gate](/cli/release#the-channel-gate) uses, so the two can
   never disagree.
   - HTTP `400` means the credentials are valid (the upload is rejected for
     having no file, as expected).
   - HTTP `401` / `403` means the credentials are invalid or expired.
   - HTTP `429` means PyPI is rate limiting the account. The credentials
     are not the problem.
   - Anything else is not a verdict, and the command fails rather than
     passing.

The password is masked in the output, only its first and last four
characters are shown (one `*` per hidden character, shortened below).

It publishes nothing and names no project, so it says nothing about the
[limit on creating new projects](/cli/release#pypi-new-project-limits).
No probe can see that one.

### Example output

```
PyPI Credentials Check

[✔] TWINE_USERNAME = __token__
[✔] TWINE_PASSWORD = pypi******…******AbTA
[✔] Token format looks correct (pypi-...)

Contacting PyPI API...
[✔] Credentials valid (PyPI returned 400, expected for an empty upload)

PyPI credentials OK (PyPI).
```

---

## Requirements

| Variable | Description |
|----------|-------------|
| `TWINE_USERNAME` | Usually `__token__` for API token auth. `PYPI_USERNAME` is accepted too. |
| `TWINE_PASSWORD` | PyPI API token (starts with `pypi-`). `PYPI_PASSWORD` is accepted too. |

Generate a token at [pypi.org/manage/account/#api-tokens](https://pypi.org/manage/account/#api-tokens)
