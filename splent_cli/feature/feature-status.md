---
layout: default
title: feature:status
parent: Working with features
grand_parent: SPLENT CLI
permalink: /cli/feature/status
nav_order: 21
---

# feature:status
{: .no_toc }

Show the lifecycle state of every feature attached to the active product.
{: .fs-4 .fw-300 }

---

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Usage

```
splent feature:status [--json]
```

---

## Options

| Option | Description |
|--------|-------------|
| `--json` | Output the raw `splent.manifest.json` content as JSON. |

---

## Example output

```
  Feature status — sample_splent_app
  ──────────────────────────────────────────────────────────────────
  Feature                                    Mode      Progress       State
  ──────────────────────────────────────────────────────────────────
  splent_io/splent_feature_auth@v1.1.1       pinned    ●─●─●─●        active
  splent_io/splent_feature_public@v1.1.0     pinned    ●─●─●─●        active
  splent_io/splent_feature_redis@v1.1.0      pinned    ●─●─○─○        installed
  splent_io/splent_feature_mail@v1.1.0       pinned    ○─○─○─○        declared

  Last updated: 2026-03-23T12:00:00+00:00
```

The progress bar maps to the four core states: `declared ─ installed ─ migrated ─ active`.

---

## Description

Reads `splent.manifest.json` at the product root and renders a summary table with the current lifecycle state of each feature.

If `splent.manifest.json` does not exist yet, the command falls back to reading `pyproject.toml` and reports all features as `declared` — the only state the CLI can infer without a running product.

---

## Lifecycle states

| State | Meaning | Progress |
|-------|---------|----------|
| `declared` | Registered in `pyproject.toml` and symlinked. Not yet pip-installed. | `○─○─○─○` |
| `installed` | Pip-installed and importable in the Python environment. | `●─●─○─○` |
| `migrated` | Database migrations applied. Tables exist. | `●─●─●─○` |
| `active` | Flask is running with blueprints registered. | `●─●─●─●` |
| `disabled` | Installed but explicitly disabled at runtime. | (shown in grey) |

---

## JSON output

```
splent feature:status --json
```

Returns the full `splent.manifest.json`:

```json
{
  "product": "sample_splent_app",
  "schema_version": "1",
  "updated_at": "2026-03-23T12:00:00+00:00",
  "features": {
    "splent_io/splent_feature_auth@v1.1.1": {
      "namespace": "splent_io",
      "name": "splent_feature_auth",
      "version": "v1.1.1",
      "mode": "pinned",
      "state": "active",
      "declared_at": "2026-03-23T12:00:00+00:00",
      "installed_at": "2026-03-23T12:05:00+00:00",
      "migrated_at": "2026-03-23T12:06:00+00:00",
      "updated_at": "2026-03-23T12:10:00+00:00"
    }
  }
}
```

---

## When states are updated

| Operation | State change |
|-----------|-------------|
| `splent feature:add` | → `declared` |
| `splent feature:attach` | → `declared` |
| `splent product:sync` / `00_install_features.sh` | → `installed` |
| `splent db:upgrade` / `04_handle_migrations.sh` | → `migrated` |
| Flask startup (`FeatureManager.register_features`) | → `active` |
| `splent feature:remove` / `splent feature:detach` | entry removed |

---

## Requirements

- A product must be selected (`splent product:select`).
- `SPLENT_APP` must be set.
