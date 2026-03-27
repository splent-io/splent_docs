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
  ─────────────────────────────────────────────────────────────────────────────
  Feature                                        Mode      Progress   State
  ─────────────────────────────────────────────────────────────────────────────
  splent_io/splent_feature_auth@v1.2.5           pinned    ●─●─●─●   active
  splent_io/splent_feature_confirmemail@v1.2.5   pinned    ●─●─●─●   active
  splent_io/splent_feature_mail@v1.2.5           pinned    ●─●─○─○   installed
  splent_io/splent_feature_profile@v1.2.5        pinned    ●─●─●─●   active
  splent_io/splent_feature_public@v1.2.5         pinned    ●─●─●─●   active
  splent_io/splent_feature_redis@v1.2.5          pinned    ●─●─○─○   installed
  splent_io/splent_feature_reset@v1.2.5          pinned    ●─●─●─●   active

  ─────────────────────────────────────────────────────────────────────────────
  Progress: declared → installed → migrated → active
  Modes:    pinned = versioned release   editable = local development

  Last updated: 2026-03-26T09:50:45+00:00
```

### Reading the table

- **Feature**: namespace/name@version as declared in `pyproject.toml`
- **Mode**: `pinned` (versioned release, cyan) or `editable` (local development, magenta)
- **Progress**: visual dots mapping to the four core states
- **State**: current lifecycle state with color coding

---

## Description

Reads `splent.manifest.json` at the product root and renders a summary table with the current lifecycle state of each feature.

Only features declared in the current `pyproject.toml` are shown. Stale entries from previous versions are hidden — run `splent product:sync` to clean them up.

If `splent.manifest.json` does not exist yet, the command falls back to reading `pyproject.toml` and reports all features as `declared`.

---

## Lifecycle states

| State | Color | Meaning | Progress |
|-------|-------|---------|----------|
| `declared` | yellow | Registered in `pyproject.toml` and symlinked. Not yet pip-installed. | `●─○─○─○` |
| `installed` | bright cyan | Pip-installed and importable in the Python environment. | `●─●─○─○` |
| `migrated` | blue | Database migrations applied. Tables exist. | `●─●─●─○` |
| `active` | green | Flask is running with blueprints registered. End-user visible. | `●─●─●─●` |
| `disabled` | grey | Installed but explicitly disabled at runtime. | (shown in grey) |

---

## When states are updated

| Operation | State change | Who triggers it |
|-----------|-------------|-----------------|
| `splent feature:add` / `feature:attach` | → `declared` | Developer (CLI) |
| `splent product:sync` | ensures `declared` for new entries, cleans stale | Developer (CLI) |
| `00_install_features.sh` (pip install) | declared → `installed` | Startup script |
| `splent db:upgrade` / `db:migrate` | installed → `migrated` | Developer or startup script |
| `splent db:reset` | re-applies → `migrated` | Developer (CLI) |
| Flask startup (`FeatureManager.register_features`) | migrated → `active` | Application factory |
| `splent db:rollback` | migrated → `installed` (if fully rolled back) | Developer (CLI) |
| `splent feature:remove` / `feature:detach` | entry removed | Developer (CLI) |

---

## State guards

Commands that modify feature structure are blocked if the feature is in `migrated` or `active` state:

| Blocked command | Required action first |
|----------------|----------------------|
| `feature:remove` | `splent db:rollback <feature>` |
| `feature:detach` | `splent db:rollback <feature>` |
| `feature:edit` | `splent db:rollback <feature>` |
| `feature:upgrade` | `splent db:rollback <feature>` |

Use `--force` to bypass these guards when you know what you're doing.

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
  "updated_at": "2026-03-26T09:50:45+00:00",
  "features": {
    "splent_io/splent_feature_auth@v1.2.5": {
      "namespace": "splent_io",
      "name": "splent_feature_auth",
      "version": "v1.2.5",
      "mode": "pinned",
      "state": "active",
      "declared_at": "2026-03-26T09:47:00+00:00",
      "installed_at": "2026-03-26T09:47:30+00:00",
      "migrated_at": "2026-03-26T09:47:45+00:00",
      "updated_at": "2026-03-26T09:48:00+00:00"
    }
  }
}
```

---

## Requirements

- A product must be selected (`splent product:select`).
- `SPLENT_APP` must be set.

## See also

- [Feature lifecycle](/foundations/feature-lifecycle) — full state machine documentation
- [Feature state — splent.manifest.json](/foundations/sources-of-truth/feature-state) — manifest format reference
- [product:sync](/cli/product/sync) — sync features and clean stale manifest entries
