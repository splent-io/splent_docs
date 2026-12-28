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

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`feature:status` shows how far each feature of the selected product has got, from declared to active. Run it when a feature does not show up in the app.

```bash
splent feature:status
```

```
  Feature status · my_first_app
  ──────────────────────────────────────────────────────────────────
  Feature                                    Mode      Progress   State
  ─────────────────────────────────────────────────────────────────────────
  splent_io/splent_feature_accounts@v1.2.0   pinned    ●─●─●─●  active
  splent_io/splent_feature_mailer@v1.3.2     pinned    ●─●─○─○  installed
  splent_io/splent_feature_notes             editable  ●─●─●─●  active

  ─────────────────────────────────────────────────────────────────────────
  Progress: declared → installed → migrated → active
  Modes:    pinned = versioned release   editable = local development

  Last updated: 2026-10-31T09:50:45+00:00
```

| Option | What it does |
|--------|--------------|
| [`--integrity`](#integrity-check) | Checks the states against what is on disk and in the container |
| [`--fix`](#auto-fix) | Runs the check and repairs a missing link or package |
| [`--timeline`](#timeline) | Draws the history of each feature |
| `--json` | Prints the raw `splent.manifest.json`, described in [Feature state](/foundations/sources-of-truth/feature-state) |

It needs a selected product (`SPLENT_APP`). The pip check and its fix also need the product running.

---

## Reading the states

| State | Means | What moves it on |
|-------|-------|------------------|
| `declared` | In `pyproject.toml` and linked | The product's start installs it |
| `installed` | Installed and importable | `db:upgrade` applies its migrations |
| `migrated` | Its tables exist | The app registers it at start |
| `active` | Running in the app | |
| `disabled` | Installed and turned off at runtime | |

A feature without migrations leaves the third dot empty. One with all its migrations rolled back returns to `installed`. More in [Feature lifecycle](/foundations/feature-lifecycle).

---

## Checking the state against reality
{: #integrity-check }

```bash
splent feature:status --integrity
```

```
  splent_feature_mailer
    [✔] Symlink: OK
    [✖] pip: not pip-installed

  4 passed, 1 failed.
```

| Check | Passes when |
|-------|-------------|
| **Symlink** | The link under `features/` resolves |
| **pip** | The package is installed in the web container, at the pinned version. Checked from `installed` on |
| **Migrations** | A `migrated` or `active` feature has migration files. The database is not read |

With the web container stopped, every pip line reads `not verified`. Right after [`feature:upgrade`](/cli/feature/upgrade), a `declared` feature still at the older version passes, with the hint to run `splent product:restart`.

---

## Fixing what the check finds
{: #auto-fix }

```bash
splent feature:status --fix
```

```
    Fixing pip → installing splent_feature_mailer...
    ✔ pip install fixed (restart the app or let the reloader pick it up).
```

`--fix` runs the check, restores a missing symlink with `product:resolve` and installs a missing package in the web container with `pip install -e`. In production it installs nothing. Rebuild the image with `splent product:derive --prod`.

---

## Seeing the history
{: #timeline }

```bash
splent feature:status --timeline
```

```
  09:00:12  ┬─○ notes  declared
            └─○ mailer  declared
            │
  09:00:30  ──◐ notes  installed
            │
  NOW     ──● 2 feature(s) notes, mailer
```

The oldest transition comes first. Transitions in the same second share a timestamp.

---

## Messages

| Message | What to do |
|---------|------------|
| `splent.manifest.json not found` | Every feature shows as `declared`. Start the product |
| `<n> stale entries hidden` | The manifest has features `pyproject.toml` no longer declares. Run `splent product:resolve` |
| `pip: installed <x>, product pins <y>` | Run `splent product:restart` |
| `pip: not verified, ... is not running` | Start the product with `splent product:up --dev` |
| `Pinned snapshot <name>@<version> not found` | Run `splent product:resolve` to fetch it |

---

## See also

- [Feature lifecycle](/foundations/feature-lifecycle) explains the state machine.
- [`product:resolve`](/cli/product/resolve) syncs the features and drops stale entries.
