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

Detect and remove scaffold stubs from a feature.
{: .fs-4 .fw-300 }

---

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Usage

```
splent feature:clean <feature_ref> [--apply]
```

---

## Description

Analyzes a feature's source files to detect which [archetype](/foundations/feature-anatomy/archetypes) it really is (`full`, `light`, `config`, or `service`), then identifies the following kinds of files.

- **Not needed** by the detected archetype and still exactly what `feature:create` wrote (e.g., an untouched `config.py` in a `light` feature)
- **Empty stubs** with no real content (scaffold placeholders with only comments or `pass`)

Only files and directories that `feature:create` writes are ever considered. A module it never writes (forms helpers, `decorators.py`, `seed_media/` and so on) is always kept, and so is any module that another module of the package imports.

The feature must be an editable one at the workspace root (`<workspace>/<feature_name>/`).

By default this is a **dry-run**. It shows what would be removed without touching anything. Use `--apply` to actually delete the files.

---

## Example

A feature scaffolded as `full`. The developer deleted the sample model and route (`models.py` and `routes.py`), wrote real code only in `config.py` and left the rest of the scaffold untouched.

```
$ splent feature:clean splent_feature_redis

  feature:clean — splent_feature_redis
  ────────────────────────────────────────────────────────

  Detected archetype: config
  Infrastructure feature (config.py only)

  Will remove (13 items):

    📁 assets  (not needed)
       commands.py  (not needed)
       forms.py  (not needed)
       hooks.py  (not needed)
    📁 migrations  (no migrations)
       seeders.py  (not needed)
       signals.py  (not needed)
    📁 templates  (not needed)
    📁 translations  (empty)
    📁 tests/e2e  (not needed)
    📁 tests/functional  (not needed)
    📁 tests/integration  (not needed)
    📁 tests/load  (not needed)

  Dry-run — run with --apply to remove these files.
```

The list holds only entries that are still what `feature:create` wrote. A file you had edited would not appear. `services.py` and `repositories.py` stay too, because `__init__.py` imports `services.py`, which imports `repositories.py`.

Then run it again with `--apply` to actually clean. The confirmation defaults to No, so press `y` to go ahead. After removing, the command updates the feature contract itself (the same `update_contract()` that `feature:contract --write` uses).

```
$ splent feature:clean splent_feature_redis --apply
  ...
  Proceed? [y/N]: y

  ✅ Removed 13 item(s).
  ✅ Contract updated.
```

---

## How archetype detection works

The command reads actual file contents (not metadata) to determine the real archetype.

| Check | Result |
|-------|--------|
| `models.py` has `db.Column` | **full** |
| `routes.py` has `@<bp>.route(...)` or `add_url_rule(...)` | **light** |
| `services.py` has real methods | **service** |
| None of the above | **config** |

---

## What gets removed

A file the detected archetype does not use is removed as **not needed** only when it is an empty stub or still exactly what `feature:create` wrote. One the archetype does use is removed only when it is an empty stub (labelled **empty stub**). A file you have added code to is never removed, and neither is a module another module of the package imports.

| File/Directory | Removed when |
|---------------|-------------|
| `routes.py` | No route decorators, no `add_url_rule` calls and no other code (a file that only imports the blueprint counts as empty) |
| `services.py` | No method other than dunders does more than `pass`, `...` or a docstring (annotated signatures included) |
| `repositories.py` | Same as `services.py`, and no `__init__` that calls `super().__init__(<model>)` |
| `seeders.py` | Every call is `self.seed(...)` with nothing to seed (an empty list, or a name only bound to an empty list) |
| `hooks.py`, `signals.py`, `config.py`, `commands.py`, `forms.py`, `models.py` | Nothing but docstrings, imports, `pass`, names bound to an empty value (`cli_commands = []`) and undecorated functions whose body is only `pass`, `...` or a docstring. Any call (`replace_template_hook`, a `.connect(...)`), class, decorated function or function that does something is code. `models.py` also keeps any `db.Column` |
| `templates/`, `assets/` | Empty directory, or, when the archetype does not use it, only the files `feature:create` wrote |
| `translations/` | Empty directory (only `.gitkeep`) |
| `migrations/` | The archetype is not `full` and `versions/` holds no `.py` file. A `full` feature always keeps `migrations/`, even before its first `db:migrate`, because nothing recreates `env.py`, `alembic.ini` or `script.py.mako` |
| `tests/integration/`, `tests/e2e/`, `tests/load/` | The archetype is not `full` and the directory holds only the files `feature:create` wrote |
| `tests/functional/` | The archetype is `config` or `service` and the directory holds only the files `feature:create` wrote |

Apart from `models.py` and `routes.py`, a file that is exactly what `feature:create` generated also counts as a stub. That is why the sample `hello` command of an untouched `commands.py` is removed.

Every target is checked before anything is deleted. If one is not an entry of the feature package, the command prints `Refusing to remove a path outside the feature package: <path>` and `Nothing was removed.` A symlinked entry is unlinked and its target is left alone. A feature reference whose package resolves outside the workspace is refused with `Refusing to clean a package outside the workspace: <path>`.

Only the package directory `src/<namespace>/<feature>/` is examined. `__init__.py`, `tests/conftest.py`, `tests/unit/` and everything outside the package (`pyproject.toml`, `.gitignore`, `MANIFEST.in`, `docker/`) are never removed.

---

## When to use

- After scaffolding a `full` feature and realizing you don't need most of it
- When auditing features for unnecessary files
- Before a release to reduce package size

---

## Requirements

- A product must be selected (`SPLENT_APP` set).

---

## See also

- [`feature:create`](/cli/feature/create). Scaffold with the right type from the start
- [`feature:contract`](/cli/feature/contract). Update the contract after cleaning
- [Feature archetypes](/foundations/feature-anatomy/archetypes). When to use each type
