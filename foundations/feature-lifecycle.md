---
layout: default
title: Feature lifecycle
parent: Foundations
permalink: /foundations/feature-lifecycle
nav_order: 1
---

# Feature lifecycle
{: .no_toc }

In {% include splent.html %}, a feature is not just a Python module or a folder inside a product.
It is a first-class unit in the product line, with an **explicit lifecycle** that spans configuration, installation, database evolution, and runtime activation.

State transitions are triggered by CLI commands, startup scripts, and the Flask application factory. The current state of every feature is persisted in `splent.manifest.json` — the product's source of truth for feature health.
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
                   product:resolve /         │  │ feature:remove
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
- `splent product:resolve` — ensures all features have at least a "declared" entry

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
- The `00_install_features.sh` startup script (runs `pip install -e` and advances manifest)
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
- `splent db:upgrade` — applies pending migrations and advances manifest to "migrated"
- `splent db:migrate` — generates + applies migrations and advances manifest
- The `03_initialize_migrations.sh` startup script (calls `splent db:migrate` to generate migrations)
- The `04_handle_migrations.sh` startup script (calls `splent db:upgrade` to apply migrations)

Reversed by:
- `splent db:rollback` — rolls back migrations, returns to *installed*
- `splent db:reset` — drops all tables and re-applies (returns to *migrated*)

At this stage:
- Tables exist and are ready
- Data persistence is available for this feature
- No blueprints are registered yet

{: .warning }
Removing a *migrated* feature requires running `splent db:rollback <feature>` first. The CLI will block `feature:remove`, `feature:detach`, `feature:unlock`, and `feature:upgrade` on migrated features unless `--force` is used.

---

### active

The feature is running inside Flask. Blueprints are registered, routes are exposed, templates and hooks are connected.

Reached by:
- Flask startup — `FeatureManager(app).register_features()` inside `create_app()` advances each feature to "active" in the manifest automatically.

Reversed by:
- Flask shutdown (state remains "active" in the manifest until explicitly changed)

This is the only state observable by end users.

---

### disabled

The feature is installed (and possibly migrated) but **not** activated at runtime. Blueprints are not registered, routes are not exposed.

Useful for:
- Gradual rollout
- Feature flags
- Experimental functionality

---

## State guards

The lifecycle module (`splent_cli.utils.lifecycle`) enforces valid transitions:

### Blocked operations

Commands that modify a feature's structure are blocked if the feature has applied migrations or is active:

| Command | Blocked in state | Guidance |
|---------|-----------------|----------|
| `feature:remove` | migrated, active | Run `db:rollback <feature>` first |
| `feature:detach` | migrated, active | Run `db:rollback <feature>` first |
| `feature:unlock` | migrated, active | Run `db:rollback <feature>` first |
| `feature:upgrade` | migrated, active | Run `db:rollback <feature>` first |

All blocked commands accept `--force` to bypass the check when you know what you're doing.

### Automatic transitions

These transitions happen automatically — no manual intervention needed:

| Trigger | State transition | Where |
|---------|-----------------|-------|
| `pip install -e` succeeds | declared → installed | `00_install_features.sh` |
| `splent db:upgrade` succeeds | installed → migrated | `db:upgrade`, `db:migrate`, `db:reset` |
| Flask loads feature | migrated → active | `FeatureManager.register_features()` |
| `splent db:rollback` (full) | migrated → installed | `db:rollback` |
| `splent product:resolve` | (new entries) → declared | `product:resolve` |

---

## Signal-based decoupling

Starting in v1.2.7, the recommended pattern for cross-feature business logic is **signal-based decoupling** using [blinker](https://pypi.org/project/blinker/) signals.

### Problem

When a user registers through `splent_feature_auth`, other features — such as `splent_feature_profile` (create a default profile) and `splent_feature_confirmemail` (send a verification email) — need to react. Without signals, `auth` would have to import and call those features directly, creating hard coupling and breaking the modular architecture.

### Pattern

The **emitting** feature defines a signal in its services layer:

```python
# splent_feature_auth/services/auth_service.py
from blinker import Namespace

auth_signals = Namespace()
user_registered = auth_signals.signal("user_registered")
```

When the business event occurs, the feature sends the signal:

```python
user_registered.send(current_app._get_current_object(), user=new_user)
```

Each **listening** feature subscribes in its own `signals.py` module:

```python
# splent_feature_profile/signals.py
from splent_io.splent_feature_auth.services.auth_service import user_registered

@user_registered.connect
def on_user_registered(sender, **kwargs):
    user = kwargs["user"]
    # Create default profile for the new user
    ...
```

```python
# splent_feature_confirmemail/signals.py
from splent_io.splent_feature_auth.services.auth_service import user_registered

@user_registered.connect
def on_user_registered(sender, **kwargs):
    user = kwargs["user"]
    # Send verification email
    ...
```

### Key properties

- **Auth has zero knowledge** of which features listen to its signals. It only emits; it never imports downstream features.
- **Adding or removing a listener** requires no changes to the emitting feature. Install `splent_feature_profile` and the signal is connected; remove it and auth keeps working unchanged.
- **Signals are for business logic** (user created, order placed, payment received). For **presentation-layer** cross-feature integration (rendering a widget inside another feature's template), use [template hooks](/splent_cli/feature/feature-hooks) instead.

### When to use signals vs template hooks

| Mechanism | Layer | Use case |
|-----------|-------|----------|
| Blinker signals | Business logic (services) | React to domain events across features |
| Template hooks | Presentation (Jinja) | Inject HTML/components into another feature's templates |

---

## splent.manifest.json

The manifest tracks the known state of each feature. For the full format, field reference, and update rules, see [Feature state — splent.manifest.json](/foundations/sources-of-truth/feature-state).

Use `splent feature:status` to inspect the manifest:

```bash
splent feature:status
```

```
  Feature status — sample_splent_app
  ─────────────────────────────────────────────────────────────────────────────
  Feature                                        Mode      Progress   State
  ─────────────────────────────────────────────────────────────────────────────
  splent_io/splent_feature_auth@v1.2.7           pinned    ●─●─●─●   active
  splent_io/splent_feature_public@v1.2.7         pinned    ●─●─●─●   active
  splent_io/splent_feature_redis@v1.2.7          pinned    ●─●─○─○   installed
  splent_io/splent_feature_mail@v1.2.7           pinned    ●─○─○─○   declared

  ─────────────────────────────────────────────────────────────────────────────
  Progress: declared → installed → migrated → active
  Modes:    pinned = versioned release   editable = local development
```

`splent feature:status` only shows features declared in the current `pyproject.toml`. Stale entries from previous versions are hidden and can be cleaned up with `splent product:resolve`.

---

## Manifest cleanup

When upgrading features to a new version (e.g., `v1.2.2` → `v1.2.7`), the old manifest entries become stale. `splent product:resolve` automatically:

1. Removes entries for features no longer in `pyproject.toml`
2. Ensures every current feature has at least a "declared" entry

---

## Lifecycle layers

The lifecycle maps to four distinct system layers:

| Layer | States | System | Who updates manifest |
|-------|--------|--------|---------------------|
| Configuration | declared | `pyproject.toml` + symlinks | `feature:add`, `feature:attach`, `product:resolve` |
| Environment | installed | Python environment, pip | `00_install_features.sh` startup script |
| Persistence | migrated | Database schema (Alembic) | `db:upgrade`, `db:migrate`, `db:reset` |
| Runtime | active, disabled | Flask app, blueprints | `FeatureManager.register_features()` |

This explicit, layered lifecycle is what differentiates {% include splent.html %} from a conventional web framework with plugins.
In {% include splent.html %}, features are managed as structured variability units — not just importable modules — with observable, controllable, and reversible state.
