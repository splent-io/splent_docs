---
layout: default
title: Doctor
parent: SPLENT CLI
permalink: /cli/doctor
nav_order: 22
---

# doctor
{: .no_toc }

`doctor` orchestrates all diagnostic commands in sequence and reports a summary. Each phase is a standalone command you can run independently.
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
| `--fast` | Skip slow checks: `check:github`, `check:pypi`, `db:status` |

## Exit codes

- **0**: all checks passed
- **1**: one or more checks failed

---

## Phases

Doctor runs 14 phases in order. Each is a standalone command.

| # | Command | What it checks |
|---|---------|---------------|
| 1 | [`version`](/cli/misc/version) | CLI, framework, Python versions, declared features, cache status, fingerprint |
| 2 | [`check:env`](/cli/check/env) | Python, `WORKING_DIR`, `.env`, `SPLENT_APP`, `SPLENT_ENV`, CLI/framework compatibility, credentials |
| 3 | [`check:pyproject`](/cli/check/pyproject) | Parsing, project metadata, dependencies, feature declarations, UVL file |
| 4 | [`check:features`](/cli/check/features) | Per-feature: cache structure, symlink (relative), pip install, git state |
| 5 | [`check:deps`](/cli/check/deps) | Dependency resolution |
| 6 | [`check:product`](/cli/check/product) | Env vars, config overwrites, blueprint registration |
| 7 | [`feature:status`](/cli/feature/status) | Lifecycle state of each feature (declared → installed → migrated → active) |
| 8 | [`feature:outdated`](/cli/feature/outdated) | Check pinned features for newer versions on GitHub |
| 9 | [`check:docker`](/cli/check/docker) | Docker binary, Compose, daemon, running containers |
| 10 | [`check:infra`](/cli/check/infra) | Docker infrastructure: ports, services, containers, networks |
| 11 | [`product:docker`](/cli/product/docker) | Docker containers for the product and all its features |
| 12 | [`db:status`](/cli/database/status) | Migration revisions per feature (including orphan detection) |
| 13 | [`check:github`](/cli/check/github) | GitHub credentials, API authentication, rate limits |
| 14 | [`check:pypi`](/cli/check/pypi) | PyPI credentials, token format, upload endpoint |

### Running phases independently

Every phase is a standalone command:

```bash
splent check:env          # Just environment checks
splent check:features     # Just feature validation
splent feature:status     # Just lifecycle states
splent db:status          # Just migration status
splent product:docker     # Just Docker container status
```

---

## Example output

```
🩺 SPLENT Doctor

━━ version
SPLENT workspace snapshot
  CLI 1.1.1 / Framework 1.1.1 ✔ compatible
  Product: sample_splent_app 0.0.1 (7 features)

━━ check:env
  [✔] Python 3.13.12
  [✔] SPLENT_APP = sample_splent_app
  [✔] CLI 1.1.1 / Framework 1.1.1 — compatible

━━ check:features
  splent_io/splent_feature_auth@v1.2.7
  [✔] Cache OK
  [✔] Symlink OK (relative)
  [✔] pip installed

━━ feature:status
  splent_io/splent_feature_auth@v1.2.7  pinned  ●─●─●─●  active

━━ product:docker
  SOURCE                        SERVICE                   STATUS     PORTS
  splent_feature_redis@v1.2.7   splent_feature_redis      running    6380→6379
  sample_splent_app             sample_splent_app_web     running    5269→5000

━━ db:status
  splent_feature_auth → 990210b54b52

━━ Summary
  ✔ Passed: 12
  ✅ All checks passed.
```

---

## Recommended workflow

When something feels off in your workspace, run:

```bash
splent doctor
```

Then fix issues in this order:

1. **Environment** — ensure `SPLENT_APP` and `WORKING_DIR` are set correctly
2. **pyproject.toml** — fix parsing errors or missing sections
3. **Features** — rebuild cache (`product:sync`), fix broken symlinks
4. **Lifecycle** — check `feature:status` for features stuck in wrong state
5. **Docker** — start containers (`product:up --dev`)
6. **Database** — apply migrations (`splent db:upgrade`)
7. **Credentials** — configure tokens (`splent tokens`)

---

## See also

- [check:env](/cli/check/env) — Environment validation
- [check:features](/cli/check/features) — Feature cache and symlink validation
- [feature:status](/cli/feature/status) — Feature lifecycle states
- [product:docker](/cli/product/docker) — Docker container status
- [db:status](/cli/database/status) — Migration status
