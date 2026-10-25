---
layout: default
title: Feature state
parent: Sources of truth
grand_parent: Foundations
permalink: /foundations/sources-of-truth/feature-state
nav_order: 3
---

# Feature state (splent.manifest.json)
{: .no_toc }

`<product>/splent.manifest.json` records where each feature of the product stands in its lifecycle. `pyproject.toml` says which features the product has, the UVL says the combination is valid, and the manifest says whether each one is installed, migrated and active.
{: .fs-5 .fw-300 }

---

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Format

```json
{
  "product": "sample_splent_app",
  "schema_version": "1",
  "updated_at": "2026-03-23T12:00:00Z",
  "features": {
    "splent_io/splent_feature_notes@v1.2.7": {
      "namespace": "splent_io",
      "name": "splent_feature_notes",
      "version": "v1.2.7",
      "mode": "pinned",
      "state": "declared",
      "declared_at": "2026-03-23T12:00:00Z",
      "installed_at": null,
      "migrated_at": null,
      "updated_at": "2026-03-23T12:00:00Z"
    },
    "splent_io/splent_feature_cache@v1.2.7": {
      "namespace": "splent_io",
      "name": "splent_feature_cache",
      "version": "v1.2.7",
      "mode": "pinned",
      "state": "active",
      "declared_at": "2026-03-22T09:00:00Z",
      "installed_at": "2026-03-22T09:05:00Z",
      "migrated_at": null,
      "updated_at": "2026-03-23T10:00:00Z"
    }
  }
}
```

| Field | Description |
|-------|-------------|
| `namespace` | Filesystem-safe namespace (`splent_io`, `myorg`) |
| `name` | Package name (`splent_feature_notes`) |
| `version` | The pinned tag, or `null` for an editable feature |
| `mode` | `"pinned"` or `"editable"`, derived from the entry in `pyproject.toml` |
| `state` | `declared`, `installed`, `migrated`, `active` or `disabled` |
| `declared_at` | When the feature was added to the product |
| `installed_at` | When its install completed |
| `migrated_at` | When `db:upgrade` completed |
| `updated_at` | When the entry last changed |

What each state means, and what moves a feature between them, is in [States](/foundations/feature-lifecycle/states). `cache` above is active without a migration date because it ships no `migrations/` directory.

---

## When it is updated

| Operation | Change |
|-----------|--------|
| `feature:add`, `feature:attach` | Entry created as `declared` |
| `feature:remove`, `feature:detach` | Entry removed |
| `product:resolve` | Entries no longer in `pyproject.toml` removed, every declared feature given at least a `declared` entry |
| `00_install_features.sh` | Advanced to `installed`, after checking with `pip show` and the feature's path |
| `db:upgrade`, `db:reset` (and `04_handle_migrations.sh`, which runs `db:upgrade`) | Advanced to `migrated` |
| The app's start | Once every feature has loaded and the template overrides are applied, each feature at `migrated` or later is advanced to `active`, and so is any feature without a `migrations/` directory. Only when the CLI is installed. A failed start writes nothing |

---

## Who reads it

| Consumer | Why |
|----------|-----|
| [`feature:status`](/cli/feature/status) | Shows each feature's progress |
| `doctor` | Cross-checks the manifest against `pyproject.toml` |
| `splent_framework` (`FeatureManager`) | Reads each state before advancing it to `active` |

The framework does not use the manifest to decide what to load. Every feature declared in `pyproject.toml` loads, whatever its recorded state.

---

## Inspecting it

[`splent feature:status`](/cli/feature/status) shows each declared feature's progress, and `--json` prints the raw manifest. Without a manifest it reads `pyproject.toml` and reports every feature as `declared`. [Manifest](/foundations/feature-lifecycle/manifest) shows the output and how `product:resolve` cleans stale entries.

---

## See also

- [Feature lifecycle](/foundations/feature-lifecycle). The states and what moves a feature between them
- [`feature:status`](/cli/feature/status). Inspect the manifest
- [pyproject.toml](/foundations/sources-of-truth/pyproject). Declares which features are included
