---
layout: default
title: Feature lifecycle
nav_order: 3
---

# Feature lifecycle
{: .no_toc }

In {% include splent.html %}, a feature is not just a Python module or a folder inside a product.
It is a first-class unit in the product line, with an **explicit lifecycle** that spans configuration, installation, database evolution, and runtime activation.

State transitions are triggered by CLI commands and startup scripts. The current state of every feature is persisted in `splent.manifest.json` — the product's source of truth for feature health.
{: .fs-4 .fw-300 }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Finite state machine

```
                      feature:create
                      feature:clone
                      feature:fork
         (absent) ──────────────────→ [cached]
                                          │
                      feature:add         │        feature:discard
                      feature:attach      ▼        feature:delete
                                     [declared] ─────────────────→ (absent)
                                          │  ▲
                   product:sync /         │  │ feature:remove
                   pip install            │  │ feature:detach
                                          ▼  │
                                     [installed]
                                          │  ▲
                       splent db:upgrade  │  │ splent db:rollback
                       splent db:migrate  │  │
                                          ▼  │
                                     [migrated]
                                          │
                     Flask startup        │
                     (FeatureManager      │
                      .register_features) │
                                          ▼
                                      [active]
                                          │  ▲
                          feature:disable │  │ feature:enable
                                          ▼  │
                                     [disabled]
```

---

## States

### absent

The feature does not exist in the workspace. No cache entry, no product reference.

---

### cached

The feature exists in `.splent_cache/features/<namespace>/<name>/` but has not been linked to any product.

Reached by:
- `splent feature:create <ns>/<name>` — creates a new feature scaffold
- `splent feature:clone <ns>/<name>` — clones from GitHub
- `splent feature:fork <ns>/<name>` — forks and clones

---

### declared

The feature is registered in the product's `pyproject.toml` and a symlink exists under `features/`. No Python installation has occurred yet.

Reached by:
- `splent feature:add <ns>/<name>` — editable (unversioned) feature
- `splent feature:attach <ns>/<name> <version>` — pinned release

Reversed by:
- `splent feature:remove` — removes from product, returns feature to *cached*
- `splent feature:detach` — removes versioned reference, returns to *cached*

At this stage:
- `pyproject.toml` contains the feature entry
- `splent.manifest.json` records `state: declared`
- No code is imported, no routes are active

---

### installed

The feature's Python package and dependencies are installed in the environment. The feature is importable.

Reached by:
- `splent product:sync` or the `00_install_features.sh` startup script
- Manual `pip install -e .` inside the feature directory

Reversed by:
- Environment reset / `product:clean`

At this stage:
- `sys.path` includes the feature source
- Models, services, forms are importable
- No Flask app context exists yet

---

### migrated

The feature's database schema is applied. All its models have corresponding tables in the database.

Reached by:
- `splent db:upgrade` or the `04_handle_migrations.sh` startup script

Reversed by:
- `splent db:rollback` — rolls back migrations, returns to *installed*

At this stage:
- Tables exist and are ready
- Data persistence is available for this feature
- No blueprints are registered yet

{: .warning }
Removing a *migrated* feature requires manual data handling. The feature's tables and data remain until explicitly rolled back.

---

### active

The feature is running inside Flask. Blueprints are registered, routes are exposed, templates and hooks are connected.

Reached by:
- Flask startup — `FeatureManager(app).register_features()` inside `create_app()`

Reversed by:
- Flask shutdown (state returns to *migrated*)

This is the only state observable by end users.

---

### disabled

The feature is installed (and possibly migrated) but **not** activated at runtime. Blueprints are not registered, routes are not exposed.

Useful for:
- Gradual rollout
- Feature flags
- Experimental functionality

---

## splent.manifest.json

Every product has a `splent.manifest.json` file that tracks the **known state** of each feature. It is the authoritative record the CLI uses to answer "what state are my features in?".

### Location

```
<workspace>/
└── <product_name>/
    ├── pyproject.toml
    ├── splent.manifest.json   ← here
    └── src/
```

### Format

```json
{
  "product": "sample_splent_app",
  "schema_version": "1",
  "updated_at": "2026-03-23T12:00:00Z",
  "features": {
    "splent_io/splent_feature_auth@v1.1.1": {
      "namespace": "splent_io",
      "name": "splent_feature_auth",
      "version": "v1.1.1",
      "mode": "pinned",
      "state": "declared",
      "declared_at": "2026-03-23T12:00:00Z",
      "installed_at": null,
      "migrated_at": null,
      "updated_at": "2026-03-23T12:00:00Z"
    },
    "splent_io/splent_feature_redis@v1.1.0": {
      "namespace": "splent_io",
      "name": "splent_feature_redis",
      "version": "v1.1.0",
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

### Field reference

| Field | Description |
|-------|-------------|
| `namespace` | Filesystem-safe namespace (`splent_io`, `myorg`) |
| `name` | Feature package name (`splent_feature_auth`) |
| `version` | Pinned version tag, or `null` for editable |
| `mode` | `"pinned"` (versioned release) or `"editable"` (development) |
| `state` | Current lifecycle state |
| `declared_at` | When the feature was first added to the product |
| `installed_at` | When `pip install` completed (set by startup scripts) |
| `migrated_at` | When `db:upgrade` completed (set by startup scripts) |
| `updated_at` | Last time this entry was modified |

### When it is updated

| Operation | Manifest change |
|-----------|----------------|
| `splent feature:add` | Entry created with `state: declared` |
| `splent feature:attach` | Entry created with `state: declared` |
| `splent feature:remove` | Entry removed |
| `splent feature:detach` | Entry removed |
| `00_install_features.sh` | State advanced to `installed` |
| `04_handle_migrations.sh` | State advanced to `migrated` |
| Flask startup | State advanced to `active` |

---

## splent feature:status

The `splent feature:status` command reads `splent.manifest.json` and displays a summary table with lifecycle progress for each feature.

```
  Feature status — sample_splent_app
  ──────────────────────────────────────────────────────────────────
  Feature                                    Mode      Progress       State
  ──────────────────────────────────────────────────────────────────
  splent_io/splent_feature_auth@v1.1.1       pinned    ●─●─●─●        active
  splent_io/splent_feature_public@v1.1.0     pinned    ●─●─●─●        active
  splent_io/splent_feature_redis@v1.1.0      pinned    ●─●─○─○        installed
  splent_io/splent_feature_mail@v1.1.0       pinned    ○─○─○─○        declared
```

Progress dots represent: `declared ─ installed ─ migrated ─ active`

If `splent.manifest.json` does not exist, the command falls back to reading `pyproject.toml` and reports all features as `declared`.

Pass `--json` to output the raw manifest:

```bash
splent feature:status --json
```

---

## Lifecycle layers

The lifecycle maps to four distinct system layers:

| Layer | States | System |
|-------|--------|--------|
| Configuration | declared | `pyproject.toml` + symlinks |
| Environment | installed | Python environment, pip |
| Persistence | migrated | Database schema (Alembic) |
| Runtime | active, disabled | Flask app, blueprints |

This explicit, layered lifecycle is what differentiates {% include splent.html %} from a conventional web framework with plugins.
In {% include splent.html %}, features are managed as structured variability units — not just importable modules — with observable, controllable, and reversible state.
