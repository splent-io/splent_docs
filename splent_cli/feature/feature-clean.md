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

## Introduction

`feature:clean` removes the scaffold your feature does not use. It reads your code to find the feature's real [archetype](/foundations/feature-anatomy/archetypes), then lists what [`feature:create`](/cli/feature/create) wrote and you never filled in. Run it after you scaffold, or before a release.

```bash
splent feature:clean splent_feature_cache
```

```
  feature:clean — splent_feature_cache
  ────────────────────────────────────────────────────────

  Detected archetype: config
  Infrastructure feature (config.py only)

  Will remove (8 items):

    📁 assets  (not needed)
       commands.py  (not needed)
       forms.py  (not needed)
       hooks.py  (not needed)
    📁 migrations  (no migrations)
    📁 templates  (not needed)
    📁 tests/functional  (not needed)
    📁 tests/integration  (not needed)

  Dry-run — run with --apply to remove these files.
```

Nothing is deleted until you pass `--apply`.

---

## Removing the files

```bash
splent feature:clean splent_feature_cache --apply
```

It lists the same files and asks first. The answer defaults to No.

```
  Proceed? [y/N]: y

  ✅ Removed 8 item(s).
  ✅ Contract updated.
```

The feature's contract is then written again, as `feature:contract --write` writes it.

---

## How the archetype is detected
{: #how-archetype-detection-works }

| Your code has | Archetype |
|---------------|-----------|
| A `db.Column` in `models.py`, or a migration in `migrations/versions/` | `full` |
| A `@<bp>.route(...)` or `add_url_rule(...)` in `routes.py` | `light` |
| A method in `services.py` that does something | `service` |
| None of these | `config` |

The first row that matches decides.

---

## What it removes and what it keeps
{: #what-gets-removed }

Only what `feature:create` writes is a candidate. A file goes when it is an empty stub, or when the archetype does not need it and it is still exactly as the scaffold wrote it. A directory goes when it is empty, or holds only scaffold files the archetype does not need.

A file you added code to stays. So does a module another module of the package imports.

| Kept always | Why |
|-------------|-----|
| `__init__.py`, `tests/conftest.py`, `tests/unit/` | Every feature needs them |
| `migrations/` of a `full` feature | Nothing recreates `env.py`, `alembic.ini` or `script.py.mako` |
| Anything `feature:create` never writes | It is yours |
| Everything outside the package | `pyproject.toml`, `docker/` and the rest are never read |

Test folders follow the archetype. `full` keeps them all, `light` keeps `unit` and `functional`, and the others keep `unit`.

---

## Advanced

{: .note }
> A stub is a file with nothing but docstrings, imports, `pass`, names bound to an empty value (`cli_commands = []`) and undecorated functions that do nothing. Any call, class or decorated function is code. A file that only imports the blueprint counts as an empty `routes.py`.

{: .note }
> A symlinked entry is unlinked, and its target is left alone. A symlinked `tests/` is never searched.

---

## Reference

### Arguments and options

| Argument or option | Description |
|--------------------|-------------|
| `FEATURE_REF` | The feature, `splent_feature_cache` or `splent-io/splent_feature_cache`, at the workspace root |
| `--apply` | Delete the listed files, after a confirmation |

### Messages

| Message | Exit | What to do |
|---------|------|------------|
| `Feature is already clean.` | 0 | Nothing to do |
| `Feature not found: <path>` | 1 | Clean an editable copy at the workspace root |
| `Source directory not found: <path>` | 1 | Pass the namespace the package uses |
| `Refusing to clean a package outside the workspace` | 1 | Check the feature's links |
| `Refusing to remove a path outside the feature package` | 1 | Nothing was removed. Check the symlinks inside the package |
| `Could not remove <path>` | 1 | Fix the cause, such as permissions, and run it again |
| `Could not update contract` | 0 | Run `splent feature:contract --write` |

---

## Requirements

- A selected product (`SPLENT_APP`).
- The feature as an editable copy at the workspace root, `<workspace>/<feature>/`.

---

## See also

- [`feature:create`](/cli/feature/create) scaffolds the right type from the start.
- [`feature:contract`](/cli/feature/contract) infers and writes the contract.
- [Feature archetypes](/foundations/feature-anatomy/archetypes) explains when to use each type.
