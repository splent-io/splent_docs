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

Removes the scaffold a feature does not use. It detects the feature's real [archetype](/foundations/feature-anatomy/archetypes) from its code and lists what [`feature:create`](/cli/feature/create) wrote that is still untouched or empty. Run it after scaffolding or before a release. Nothing is deleted without `--apply`.

---

## Example

A feature scaffolded as `full`. The developer deleted `models.py` and `routes.py`, wrote real code only in `config.py` and left the rest untouched.

```
$ splent feature:clean splent_feature_cache

  feature:clean — splent_feature_cache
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

A file you had edited would not appear. `services.py` and `repositories.py` stay because `__init__.py` imports `services.py`, which imports `repositories.py`.

```
$ splent feature:clean splent_feature_cache --apply
  ...
  Proceed? [y/N]: y

  ✅ Removed 13 item(s).
  ✅ Contract updated.
```

## Options

| Option | Description |
|--------|-------------|
| `--apply` | Delete the listed files, after a confirmation that defaults to No. Without it the command only lists them. |

---

## What it does

1. Reads the package `src/<namespace>/<feature>/` of the editable copy at the workspace root.
2. Detects the archetype from the file contents (see [below](#how-archetype-detection-works)).
3. Lists what it would remove (see [What gets removed](#what-gets-removed)).
4. With `--apply`, checks every target, asks for confirmation and deletes them.
5. Updates the feature contract, with the same `update_contract()` that `feature:contract --write` uses.

## How archetype detection works

| Check | Result |
|-------|--------|
| `models.py` has `db.Column`, or `migrations/versions/` holds a migration (`.py`) | **full** |
| `routes.py` has `@<bp>.route(...)` or `add_url_rule(...)` | **light** |
| `services.py` has real methods | **service** |
| None of the above | **config** |

The first check that matches decides. A feature with migrations of its own and no model is `full` since CLI 1.45: it owns a schema history every product runs, as a feature does once it drops its scaffold model and keeps the migrations that removed its table. It used to be labelled `light`, the archetype without migrations, although its `migrations/` was kept.

## What gets removed

Only what `feature:create` writes is considered. A file the archetype does not use goes (**not needed**) when it is an empty stub or still exactly what `feature:create` wrote. A file the archetype uses goes only when it is an empty stub. A file you added code to stays, and so does a module another module of the package imports.

| File or directory | Removed when |
|---------------|-------------|
| `routes.py` | No route decorators, no `add_url_rule` calls and no other code. A file that only imports the blueprint counts as empty |
| `services.py` | No method other than dunders does more than `pass`, `...` or a docstring, annotated signatures included |
| `repositories.py` | Same as `services.py`, and no `__init__` that calls `super().__init__(<model>)` |
| `seeders.py` | Every call is `self.seed(...)` with nothing to seed (an empty list, or a name bound only to an empty list) |
| `hooks.py`, `signals.py`, `config.py`, `commands.py`, `forms.py`, `models.py` | Nothing but docstrings, imports, `pass`, names bound to an empty value (`cli_commands = []`) and undecorated functions whose body is only `pass`, `...` or a docstring. Any call (`replace_template_hook`, a `.connect(...)`), class, decorated function or function that does something is code. `models.py` also keeps any `db.Column` |
| `templates/`, `assets/` | Empty, or, when the archetype does not use it, holding only the files `feature:create` wrote |
| `translations/` | Empty (only `.gitkeep`) |
| `migrations/` | The archetype is not `full` and `versions/` holds no `.py` file. A `full` feature always keeps `migrations/`, even before its first `db:migrate`, because nothing recreates `env.py`, `alembic.ini` or `script.py.mako` |
| `tests/integration/`, `tests/e2e/`, `tests/load/` | The archetype is not `full` and the directory holds only the files `feature:create` wrote |
| `tests/functional/` | The archetype is `config` or `service` and the directory holds only the files `feature:create` wrote |

Apart from `models.py` and `routes.py`, a file exactly as `feature:create` generated it also counts as a stub, so the sample `hello` command of an untouched `commands.py` goes. That holds for a file an earlier release of the CLI generated too, before the scaffold's wording changed.

Never removed are `__init__.py`, `tests/conftest.py`, `tests/unit/`, any module `feature:create` never writes (form helpers, `decorators.py`, `seed_media/` and so on) and everything outside the package (`pyproject.toml`, `.gitignore`, `MANIFEST.in`, `docker/`).

## Special cases

- **Nothing to remove.** It prints `Feature is already clean.`
- **A target outside the package.** It prints `Refusing to remove a path outside the feature package: <path>` and `Nothing was removed.`
- **A package that resolves outside the workspace.** It prints `Refusing to clean a package outside the workspace: <path>`.
- **A symlinked entry.** It is unlinked, and its target is left alone.

## Requirements

- A selected product (`SPLENT_APP`).
- The feature as an editable copy at the workspace root, `<workspace>/<feature_name>/`.

## See also

- [`feature:create`](/cli/feature/create). Scaffold the right type from the start
- [`feature:contract`](/cli/feature/contract). Infer and write the contract
- [Feature archetypes](/foundations/feature-anatomy/archetypes). When to use each type
