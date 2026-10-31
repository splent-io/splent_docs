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

## Introduction

`feature:status` shows where each feature of the selected product is in its lifecycle, from declared to active. It reads `splent.manifest.json`, and it can check that state against what is really on disk and in the container. Run it when a feature does not show up in the app.

```bash
splent feature:status
```

```
  Feature status — my_first_app
  ──────────────────────────────────────────────────────────────────
  Feature                                    Mode      Progress   State
  ─────────────────────────────────────────────────────────────────────────
  splent_io/splent_feature_auth@v1.2.0       pinned    ●─●─●─●  active
  splent_io/splent_feature_mailer@v1.3.2     pinned    ●─●─○─○  installed
  splent_io/splent_feature_notes             editable  ●─●─●─●  active

  ─────────────────────────────────────────────────────────────────────────
  Progress: declared → installed → migrated → active
  Modes:    pinned = versioned release   editable = local development

  Last updated: 2026-10-31T09:50:45+00:00
```

**Mode** is `pinned`, a release from the cache, or `editable`, a copy at the workspace root. **Progress** has one dot per state reached. A feature without migrations shows the third dot empty.

---

## Reading the states

| State | Means | What moves it on |
|-------|-------|------------------|
| `declared` | In `pyproject.toml` and linked | The product's start installs it |
| `installed` | Installed with pip and importable | `db:upgrade` applies its migrations |
| `migrated` | Its tables exist | The app registers its blueprints at start |
| `active` | Running in the app | |
| `disabled` | Installed and turned off at runtime | |

`db:rollback` takes a fully rolled back feature back to `installed`. [`feature:remove`](/cli/feature/remove) and [`feature:detach`](/cli/feature/detach) refuse a `migrated` feature until you roll it back. The whole state machine is in [Feature lifecycle](/foundations/feature-lifecycle).

Only the features your `pyproject.toml` declares are listed. Other manifest entries are hidden, and [`product:resolve`](/cli/product/resolve) removes them.

---

## Checking the state against reality
{: #integrity-check }

```bash
splent feature:status --integrity
```

Below the table, each feature gets up to three checks.

```
  Integrity check
  ──────────────────────────────────────────────────────────────────

  splent_feature_notes
    [✔] Symlink: OK
    [✔] pip: 1.2.0
    [✔] Migrations: 3 migration file(s) present (DB revision not verified)

  splent_feature_mailer
    [✔] Symlink: OK
    [✖] pip: not pip-installed

  4 passed, 1 failed.
```

| Check | Passes when |
|-------|-------------|
| Symlink | `features/<namespace>/<name>[@version]` exists and resolves |
| pip | The package is installed in the product's web container, at the pinned version for a pinned feature. Checked from `installed` on |
| Migrations | A `migrated` or `active` feature has migration files. The database revision is not read |

A `declared` feature that is missing, or still at an older version, passes. That is what you see right after [`feature:upgrade`](/cli/feature/upgrade), with the hint to run `splent product:restart`.

When the web container is not running, every pip line reads `not verified` and counts as neither passed nor failed. Start the product with `splent product:up --dev`.

---

## Fixing what the check finds
{: #auto-fix }

```bash
splent feature:status --fix
```

`--fix` runs the check and repairs two things. A missing symlink is fixed with `product:resolve`. A missing package is installed with `pip install -e` in the web container, and the app reloads.

```
  splent_feature_mailer
    [✔] Symlink: OK
    [✖] pip: not pip-installed
    Fixing pip → installing splent_feature_mailer...
    ✔ pip install fixed (restart the app or let the reloader pick it up).
```

In production nothing is installed, since the image carries its features. Rebuild and redeploy it with `splent product:derive --prod`.

---

## Seeing the history
{: #timeline }

```bash
splent feature:status --timeline
```

It draws every transition, oldest first. Transitions in the same second share a timestamp.

```
  Feature timeline — my_first_app

  09:00:12  ┬─○ notes  declared
            └─○ mailer  declared
            │
  09:00:30  ┬─◐ notes  installed
            └─◐ mailer  installed
            │
  09:00:45  ──◑ notes  migrated
            │
  09:01:02  ──● notes  active
            │
  NOW     ──● 2 feature(s) notes, mailer

  ○ declared   ◐ installed   ◑ migrated   ● active
```

---

## Reading the raw manifest
{: #json-output }

```bash
splent feature:status --json
```

It prints `splent.manifest.json` as it is, with the state and the time of each transition per feature. The format is in [Feature state](/foundations/sources-of-truth/feature-state).

---

## Reference

### Options

| Option | Description |
|--------|-------------|
| `--integrity` | Check the manifest against the links, the installed packages and the migrations |
| `--fix` | Repair a missing link or package. Implies `--integrity` |
| `--timeline` | Draw the lifecycle transitions |
| `--json` | Print the raw manifest |

### Messages

| Message | What to do |
|---------|------------|
| `splent.manifest.json not found — reading pyproject.toml` | Every feature shows as `declared`. Start the product, or run `product:derive` |
| `<n> stale entries hidden` | Run `splent product:resolve` |
| `pip: not pip-installed` | Run with `--fix`, or restart the product |
| `pip: installed <x>, product pins <y>` | Run `splent product:restart` |
| `pip: not verified, ... is not running` | Start the product with `splent product:up --dev` |
| `Pinned snapshot <name>@<version> not found` | Run `splent product:resolve` to fetch it |

The summary line is `✅ All <n> checks passed.` when everything passed, and otherwise counts what passed, failed and was not verified.

---

## Requirements

- A selected product (`SPLENT_APP`).
- For the pip check and its fix, the product running.

---

## See also

- [Feature lifecycle](/foundations/feature-lifecycle) explains the state machine.
- [Feature state](/foundations/sources-of-truth/feature-state) describes `splent.manifest.json`.
- [`product:resolve`](/cli/product/resolve) syncs the features and drops stale entries.
