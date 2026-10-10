---
layout: default
title: Doctor
command: doctor
parent: SPLENT CLI
permalink: /cli/doctor
nav_order: 22
---

# doctor
{: .no_toc }

Run all diagnostic checks on the workspace and report a summary.
{: .fs-4 .fw-300 }

---

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Usage

```bash
splent doctor
splent doctor --fast    # skip network and database checks
```

## Options

| Option | Description |
|--------|-------------|
| `--fast` | Skip the slow checks (`check:forge`, `check:pypi`, `db:status`) |

## Exit codes

- **0**. All checks passed
- **1**. One or more checks failed

---

## Sections

Doctor runs 11 checks organized in 4 sections. Each is a standalone command,
and its own output is printed under its name. A check that exits non zero
counts as failed, and doctor keeps going.
A check that stops with an error prints that error and counts as failed. A
check that waits for input it cannot get prints `aborted (no input)`. Doctor
never prompts and never writes. Stale feature contracts are reported by
[`check:product`](/cli/check/product#stale-contracts) with the hint
`splent feature:contract <feature> --write`.

Before the first section, doctor warns once when `WORKING_DIR` or
`SPLENT_APP` are unset or point to a missing directory, since nearly every
check resolves its paths from them.

### Environment

| Command | What it checks |
|---------|---------------|
| [`check:env`](/cli/check/env) | Python, env vars, CLI/framework versions |
| [`check:pyproject`](/cli/check/pyproject) | pyproject.toml parsing, deps, UVL |
| [`check:docker`](/cli/check/docker) | Docker binary, Compose, daemon |
| [`check:infra`](/cli/check/infra) | Docker infrastructure (ports, services, networks) |

### Product

| Command | What it checks |
|---------|---------------|
| [`check:product`](/cli/check/product) | Static links, env vars, symlinks, config files |
| [`check:features`](/cli/check/features) | Feature cache, symlinks, pip install state |
| [`feature:status`](/cli/feature/status) | Lifecycle state of each feature |

### Services

| Command | What it checks |
|---------|---------------|
| [`product:containers`](/cli/product/containers) | Docker containers for the product and features |
| [`db:status`](/cli/database/status) | Migration status per feature |

### Credentials (skipped with --fast)

| Command | What it checks |
|---------|---------------|
| [`check:forge`](/cli/check/github) | Forge credentials and API access (git.splent.io by default) |
| [`check:pypi`](/cli/check/pypi) | PyPI credentials and token format |

---

## Example output

Abridged. Each check prints its own full output where the `…` are.

```
  SPLENT Doctor

  ── Environment ──

  check:env

  [✔] Python 3.13.12
  [✔] WORKING_DIR = /workspace
  [✔] .env file found
  [✔] SPLENT_APP = my_first_app
  [✔] SPLENT_ENV = dev
  [✔] CLI 1.31.0 / Framework 1.18.1 — compatible
  [✔] SPLENT_FORGE_TOKEN set (git.splent.io)
  [✔] PyPI token set (TWINE_PASSWORD)

  check:pyproject
  …

  check:docker
  …

  check:infra
  …

  ── Product ──
  …

  ── Services ──
  …

  ── Credentials ──

  check:forge

git.splent.io Credentials Check

[✔] SPLENT_FORGE_USER = splent-dev
…
Credentials for git.splent.io OK.

  check:pypi
  …

  ── Summary ──
  Passed: 11

  All checks passed.
```

With `--fast`, the three slow checks print `(skipped)` and the summary
adds a `Skipped: 3` line.

---

## doctor vs product:validate

| Command | Purpose |
|---------|---------|
| `splent doctor` | Is my **environment** healthy? (Python, Docker, credentials, symlinks) |
| `splent product:validate` | Is my **product** valid? (UVL satisfiability, contract compatibility, import constraints, collisions between refiners) |

Run `doctor` when something is broken. Run `product:validate` before deploying.

---

## See also

- [`product:validate`](/cli/product/validate). Full product validation (UVL + contracts + imports + refiners)
- [`check:env`](/cli/check/env). Environment validation
- [`check:features`](/cli/check/features). Feature cache and symlink validation
- [`feature:status`](/cli/feature/status). Feature lifecycle states
- [`product:containers`](/cli/product/containers). Docker container status
- [`db:status`](/cli/database/status). Migration status
