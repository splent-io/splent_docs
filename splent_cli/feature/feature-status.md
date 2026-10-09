---
layout: default
title: feature:status
parent: Feature Discovery
grand_parent: SPLENT CLI
permalink: /cli/feature/status
nav_order: 2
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
splent feature:status [--json] [--integrity] [--fix] [--timeline]
```

---

## Options

| Option | Description |
|--------|-------------|
| `--json` | Output the raw `splent.manifest.json` content as JSON. |
| `--integrity` | Verify manifest state against actual system (symlinks, pip, migrations). |
| `--fix` | Auto-correct detected integrity issues (reinstall pip, recreate symlinks, etc.). Implies `--integrity`. |
| `--timeline` | Show a vertical graph of feature lifecycle transitions in GitKraken style. |

---

## Example output

```
  Feature status — sample_splent_app
  ──────────────────────────────────────────────────────────────────
  Feature                                        Mode      Progress   State
  ─────────────────────────────────────────────────────────────────────────────
  splent_io/splent_feature_auth@v1.2.7           pinned    ●─●─●─●  active
  splent_io/splent_feature_confirmemail@v1.2.7   pinned    ●─●─●─●  active
  splent_io/splent_feature_mail@v1.2.7           pinned    ●─●─○─○  installed
  splent_io/splent_feature_profile@v1.2.7        pinned    ●─●─●─●  active
  splent_io/splent_feature_public@v1.2.7         pinned    ●─●─●─●  active
  splent_io/splent_feature_redis@v1.2.7          pinned    ●─●─○─○  installed
  splent_io/splent_feature_reset@v1.2.7          pinned    ●─●─●─●  active

  ─────────────────────────────────────────────────────────────────────────────
  Progress: declared → installed → migrated → active
  Modes:    pinned = versioned release   editable = local development

  Last updated: 2026-03-26T09:50:45+00:00
```

### Reading the table

- **Feature**. The `namespace/name@version` as declared in `pyproject.toml`
- **Mode**. `pinned` (versioned release, cyan) or `editable` (local development, magenta)
- **Progress**. Visual dots mapping to the four core states
- **State**. Current lifecycle state with color coding

---

## Description

Reads `splent.manifest.json` at the product root and renders a summary table with the current lifecycle state of each feature.

Only features declared in the current `pyproject.toml` are shown. Stale entries from previous versions are hidden. Run `splent product:resolve` to clean them up.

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
| `splent product:resolve` | ensures `declared` for new entries, cleans stale | Developer (CLI) |
| `00_install_features.sh` (pip install) | declared → `installed` | Startup script |
| `splent db:upgrade` / `db:migrate` | installed → `migrated` | Developer or startup script |
| `splent db:reset` | re-applies → `migrated` | Developer (CLI) |
| Flask startup (`FeatureManager.register_features`) | migrated → `active` | Application factory |
| `splent db:rollback` | migrated → `installed` (if fully rolled back) | Developer (CLI) |
| `splent feature:remove` / `feature:detach` | entry removed | Developer (CLI) |

---

## State guards

Commands that take a feature out of the product are blocked while its migrations are applied.

| Blocked command | Blocked in state | Required action first |
|----------------|------------------|----------------------|
| `feature:remove` | `migrated` | `splent db:rollback <feature>` |
| `feature:detach` | `migrated` | `splent db:rollback <feature>` |

Use `--force` to bypass these guards when you know what you're doing.

---

## JSON output

```
splent feature:status --json
```

Returns the full `splent.manifest.json`.

```json
{
  "product": "sample_splent_app",
  "schema_version": "1",
  "updated_at": "2026-03-26T09:50:45+00:00",
  "features": {
    "splent_io/splent_feature_auth@v1.2.7": {
      "namespace": "splent_io",
      "name": "splent_feature_auth",
      "version": "v1.2.7",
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

## Integrity check

Use `--integrity` to verify that the manifest reflects the actual state of the system. The check is printed below the status table. Each feature is checked on three points.

- **Symlink**. `<product>/features/<namespace>/<name>[@version]` exists and resolves.
- **pip**. The package is installed (`pip show`), checked when the manifest says `installed` or later. For a `declared` feature, being installed already is reported as the manifest being behind.
- **Migrations**. For `migrated` and `active` features, whether migration files are present. The database revision itself is not verified (that needs a running app and database).

```
splent feature:status --integrity
```

```
  Integrity check
  ──────────────────────────────────────────────────────────────────

  splent_feature_auth
    [✔] Symlink: OK
    [✔] pip: 1.2.7
    [✔] Migrations: 3 migration file(s) present (DB revision not verified)

  splent_feature_mail
    [✔] Symlink: OK
    [✖] pip: not pip-installed

  4 passed, 1 failed.
```

With no failures the last line is `✅ All <n> checks passed.`

---

## Auto-fix

Use `--fix` to automatically correct detected integrity issues. It implies `--integrity`. A missing symlink is repaired by running `product:resolve`; a missing pip package is installed with `pip install -e` from the workspace root, or from the cache entry for a pinned feature. The fix lines are printed under the feature's checks.

```
splent feature:status --fix
```

```
  splent_feature_mail
    [✔] Symlink: OK
    [✖] pip: not pip-installed
    Fixing pip → installing splent_feature_mail...
    ✔ pip install fixed.
```

A pinned feature is never installed from a checkout at the workspace root that shares its name. When its snapshot is missing, the fix prints this line instead.

```
    ✖ Pinned snapshot <name>@<version> not found at <path>. Run 'splent product:resolve' to fetch it.
```

---

## Timeline

Use `--timeline` to display a vertical, git-graph style timeline of lifecycle transitions across all features of the product. Transitions that happened in the same second are grouped under one timestamp; a gap of more than two seconds draws a `│`, and one of more than thirty seconds is labelled with its length.

```
splent feature:status --timeline
```

```
  Feature timeline — sample_splent_app

  09:00:12  ┬─○ auth  declared
           └─○ mail  declared
            │
  09:00:30  ┬─◐ auth  installed
           └─◐ mail  installed
            │
  09:00:45  ──◑ auth  migrated
            │
  09:01:02  ──● auth  active
            │
  NOW     ──● 2 feature(s) auth, mail

  ○ declared   ◐ installed   ◑ migrated   ● active
```

### Reading the timeline

- **State symbols**. `○` declared, `◐` installed, `◑` migrated, `●` active
- **Connectors**. `──` a single transition at that time, `┬─` / `├─` / `└─` several transitions in the same second
- **NOW line**. The present, with the number of features shown

---

## Requirements

- A product must be selected (`splent product:select`).
- `SPLENT_APP` must be set.

## See also

- [Feature lifecycle](/foundations/feature-lifecycle). Full state machine documentation
- [Feature state (splent.manifest.json)](/foundations/sources-of-truth/feature-state). Manifest format reference
- [product:resolve](/cli/product/resolve). Sync features and clean stale manifest entries
