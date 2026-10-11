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

Shows the lifecycle state of every feature of the active product, read from `splent.manifest.json`. With `--integrity` it checks that state against the links, the installed packages and the migrations, and `--fix` repairs what it can.
{: .fs-4 .fw-300 }

---

## Example

```bash
splent feature:status
```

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

**Mode** is `pinned` (a versioned release, cyan) or `editable` (local development, magenta). **Progress** has one dot per core state.

## Options

| Option | Description |
|--------|-------------|
| `--json` | Print the raw `splent.manifest.json`. |
| `--integrity` | Check the manifest against the links, the packages in the product's running web container, and the migrations. See [Integrity check](#integrity-check). |
| `--fix` | Repair what the integrity check finds. Implies `--integrity`. See [Auto-fix](#auto-fix). |
| `--timeline` | Draw the lifecycle transitions of every feature as a vertical graph. See [Timeline](#timeline). |

---

## What it does

Reads `splent.manifest.json` at the product root and prints one row per feature the current `pyproject.toml` declares. Manifest entries the product does not declare are hidden, and [`product:resolve`](/cli/product/resolve) removes them. Without a manifest, every feature in `pyproject.toml` is reported as `declared`.

### Lifecycle states

| State | Colour | Meaning | Progress |
|-------|--------|---------|----------|
| `declared` | yellow | In `pyproject.toml` and linked, not installed yet | `●─○─○─○` |
| `installed` | bright cyan | Installed with pip and importable | `●─●─○─○` |
| `migrated` | blue | Migrations applied, tables exist | `●─●─●─○` |
| `active` | green | Blueprints registered by the running app | `●─●─●─●` |
| `disabled` | grey | Installed but disabled at runtime | shown in grey |

### What changes a state

| Operation | State change |
|-----------|-------------|
| `feature:add`, `feature:attach` | becomes `declared` |
| `product:resolve` | `declared` for new entries, stale entries removed |
| `00_install_features.sh` at startup | `declared` to `installed` |
| `db:upgrade`, `db:migrate` | `installed` to `migrated` |
| `db:reset` | applied again, `migrated` |
| App startup (`FeatureManager.register_features`) | `migrated` to `active` |
| `db:rollback` | `migrated` to `installed`, when fully rolled back |
| `feature:remove`, `feature:detach` | entry removed |

[`feature:remove`](/cli/feature/remove) and [`feature:detach`](/cli/feature/detach) refuse a `migrated` feature until `splent db:rollback <feature>` runs, unless you pass `--force`. The full state machine is in [Feature lifecycle](/foundations/feature-lifecycle).

---

## Integrity check

`--integrity` prints three checks per feature below the table.

| Check | Passes when |
|-------|-------------|
| **Symlink** | `<product>/features/<namespace>/<name>[@version]` exists and resolves |
| **pip** | The package is installed where the product runs, and a pinned feature at its pinned version, compared as PEP 440 (`v1.0.0-rc1` matches `1.0.0rc1`) |
| **Migrations** | A `migrated` or `active` feature has migration files. The database revision is not checked |

The pip check reads one `pip list` from the product's running web container (`<product>_web`, or `<product>_web_deploy` in prod), or uses the local interpreter when the command runs inside that container. The pinned version is enforced from `installed` on. A `declared` feature that is missing or at another version is expected, since [`feature:upgrade`](/cli/feature/upgrade) declares the new pin while the container still runs the old one. A `declared` feature already at its pinned version means the manifest is behind.

```bash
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

Right after `feature:upgrade` the line passes and gives the hint. In prod the hint reads `rebuild and redeploy with splent product:derive --prod`.

```
    [✔] pip: installed 1.2.7, product pins v1.2.8 (expected for declared state; run splent product:restart)
```

When the web container is not running, Docker is not reachable or the package list cannot be read, every pip line reads `not verified`, and counts as neither passed nor failed.

```
  Integrity check
  ──────────────────────────────────────────────────────────────────
  pip checks not verified, sample_splent_app_web is not running or docker is not reachable (start it with splent product:up --dev).

  splent_feature_auth
    [✔] Symlink: OK
    [-] pip: not verified, sample_splent_app_web is not running or docker is not reachable (start it with splent product:up --dev)
    [✔] Migrations: 3 migration file(s) present (DB revision not verified)

  2 passed, 1 not verified.
```

The last line is `✅ All <n> checks passed.` when nothing failed and everything was verified, and otherwise `<n> passed, <m> failed, <k> not verified.`, without the parts that are zero.

## Auto-fix

`--fix` runs the integrity check and repairs two things, printing each fix under the feature's checks.

- **A missing symlink**, with `product:resolve`.
- **A missing package**, with `pip install -e` where the product runs, from `/workspace/<feature>` for an editable feature or from its cache entry for a pinned one.

From the CLI container the install runs in the product's web container, and the app's `__init__.py` is then touched so the dev reloader picks it up (`Could not trigger a reload; restart the web container.` when that fails). Inside the product's own container it uses that container's interpreter. A CLI outside the product never installs a feature into its own environment. A failed or timed-out install is reported and the other features are still fixed.

```bash
splent feature:status --fix
```

```
  splent_feature_mail
    [✔] Symlink: OK
    [✖] pip: not pip-installed
    Fixing pip → installing splent_feature_mail...
    ✔ pip install fixed (restart the app or let the reloader pick it up).
```

- **In prod** the image carries its features, so nothing is installed.
  ```
      ✖ In prod the image carries its features; rebuild and redeploy it with splent product:derive --prod.
  ```
- **A pinned feature whose snapshot is missing** is never installed from a checkout at the workspace root with the same name.
  ```
      ✖ Pinned snapshot <name>@<version> not found at <path>. Run 'splent product:resolve' to fetch it.
  ```
- **The product is not running.** The pip check is not verified, so there is nothing to fix.

## Timeline

`--timeline` draws the transitions of every feature, oldest first. Transitions in the same second share one timestamp. A gap of more than two seconds draws a `│`, and one of more than thirty seconds is labelled with its length.

```bash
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

`──` is a single transition, and `┬─`, `├─` and `└─` are several in the same second.

## JSON output

`--json` prints the whole manifest.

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

## Requirements

- A selected product (`SPLENT_APP`).
- For the pip check and its fix, the product running (`splent product:up --dev`).

## See also

- [Feature lifecycle](/foundations/feature-lifecycle). The full state machine
- [Feature state](/foundations/sources-of-truth/feature-state). The `splent.manifest.json` format
- [`product:resolve`](/cli/product/resolve). Sync the features and clean stale manifest entries
