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

- **Not needed** by the detected archetype (e.g., `models.py` in a `config` feature)
- **Empty stubs** with no real content (scaffold placeholders with only comments or `pass`)

The feature must be an editable one at the workspace root (`<workspace>/<feature_name>/`).

By default this is a **dry-run**. It shows what would be removed without touching anything. Use `--apply` to actually delete the files.

---

## Example

A feature scaffolded as `full` whose only real code ended up in `config.py`.

```
$ splent feature:clean splent_feature_redis

  feature:clean — splent_feature_redis
  ────────────────────────────────────────────────────────

  Detected archetype: config
  Infrastructure feature (config.py only)

  Will remove (17 items):

    📁 assets  (not needed)
       commands.py  (not needed)
       forms.py  (not needed)
       hooks.py  (not needed)
    📁 migrations  (not needed)
       models.py  (not needed)
       repositories.py  (not needed)
       routes.py  (not needed)
       seeders.py  (not needed)
       services.py  (not needed)
       signals.py  (not needed)
    📁 templates  (not needed)
    📁 translations  (not needed)
    📁 tests/e2e  (not needed)
    📁 tests/functional  (not needed)
    📁 tests/integration  (not needed)
    📁 tests/load  (not needed)

  Dry-run — run with --apply to remove these files.
```

Then run it again with `--apply` to actually clean. After removing, the command updates the feature contract itself (the same `update_contract()` that `feature:contract --write` uses).

```
$ splent feature:clean splent_feature_redis --apply
  ...
  Proceed? [Y/n]: y

  ✅ Removed 17 item(s).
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

A file or directory the detected archetype does not use is removed as **not needed**, whatever it contains. One the archetype does use is removed only when it is an empty stub.

| File/Directory | Removed when |
|---------------|-------------|
| `models.py` | No `db.Column` definitions |
| `routes.py` | No route decorators |
| `services.py` | Only `pass` in methods |
| `repositories.py` | Only `pass` in methods |
| `hooks.py` | No `register_template_hook` calls |
| `signals.py` | No `define_signal` or `connect_signal` |
| `seeders.py` | No non-empty `self.seed([...])` call |
| `forms.py` | No `...Field(` |
| `commands.py` | No `@click.command` |
| `config.py` | No `os.getenv` / `os.environ` |
| `templates/` | Empty directory |
| `assets/` | Empty directory |
| `migrations/` | No migration versions |
| `translations/` | Empty directory |
| `tests/integration/`, `tests/e2e/`, `tests/load/` | The archetype is not `full` |
| `tests/functional/` | The archetype is `config` or `service` |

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
