---
layout: default
title: feature:clean
parent: Feature Lifecycle
grand_parent: SPLENT CLI
permalink: /cli/feature/clean
nav_order: 15
---

# feature:clean
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`feature:clean` removes the scaffold files [`feature:create`](/cli/feature/create) wrote and your feature does not use.

```bash
splent feature:clean splent_feature_cache
```

```
  Detected archetype: config
  Infrastructure feature (config.py only)

  Will remove (8 items):

    📁 assets  (not needed)
       commands.py  (not needed)
    ...
    📁 tests/integration  (not needed)

  Dry-run, run with --apply to remove these files.
```

Nothing is deleted until you pass `--apply`, which asks first and then updates the [contract](/cli/feature/contract).

```bash
splent feature:clean splent_feature_cache --apply
```

```
  Proceed? [y/N]: y

  ✅ Removed 8 item(s).
  ✅ Contract updated.
```

---

## How the archetype is detected
{: #how-archetype-detection-works }

The first row that matches decides the [archetype](/foundations/feature-anatomy/archetypes).

| Your code has | Archetype | Test folders it keeps |
|---------------|-----------|-----------------------|
| A `db.Column` in `models.py`, or a migration in `migrations/versions/` | `full` | All |
| A `@<bp>.route(...)` or `add_url_rule(...)` in `routes.py` | `light` | `unit`, `functional` |
| A method in `services.py` that does something | `service` | `unit` |
| None of these | `config` | `unit` |

---

## What it removes and what it keeps
{: #what-gets-removed }

| File | Result |
|------|--------|
| An empty stub | Removed |
| As the scaffold wrote it, and the archetype does not need it | Removed |
| With your code, or imported by another module | Kept |
| `__init__.py`, `tests/conftest.py`, `tests/unit/`, and the `migrations/` of a `full` feature | Kept |
| Not written by `feature:create`, or outside the package | Never touched |

A stub holds only docstrings, imports, `pass`, empty values such as `cli_commands = []` and undecorated functions that do nothing. Any call, class or decorated function counts as code.

---

## Reference

| Argument or option | Description |
|--------------------|-------------|
| `FEATURE_REF` | `splent_feature_cache` or `splent-io/splent_feature_cache`. An editable copy at the workspace root |
| `--apply` | Delete the listed files, after a confirmation |

| Message | Exit | What to do |
|---------|------|------------|
| `Feature is already clean.` | 0 | Nothing to do |
| `Feature not found: <path>` | 1 | Clean an editable copy at the workspace root |
| `Refusing to remove a path outside the feature package` | 1 | Nothing was removed. Check the symlinks in the package |
| `Could not update contract` | 0 | Run `splent feature:contract --write` |

It needs a selected product (`SPLENT_APP`).
