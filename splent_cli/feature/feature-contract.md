---
layout: default
title: feature:contract
parent: Working with features
grand_parent: SPLENT CLI
permalink: /cli/feature/contract
nav_order: 27
---

# feature:contract
{: .no_toc }

Infer the feature contract from source code at any time during development — no release required.
{: .fs-4 .fw-300 }

---

## Usage

```
splent feature:contract <feature_ref> [--write]
```

---

## Examples

Preview what the contract would look like (dry-run):

```
splent feature:contract splent_feature_notes
```

Infer and write to `pyproject.toml`:

```
splent feature:contract splent_feature_notes --write
```

---

## Options

| Option | Description |
|--------|-------------|
| `--write` | Write the inferred contract to `pyproject.toml`. Without this flag the command is read-only. |

---

## Description

`feature:release` infers the contract automatically as part of the release pipeline. `feature:contract` gives you the same inference **at any point during development**, so you can keep the contract accurate without having to cut a release.

The command:

1. Scans the feature source code with the same logic as `feature:release`.
2. Shows the full inferred contract.
3. Highlights any differences from what is currently written in `pyproject.toml`.
4. If `--write` is passed, rewrites `[tool.splent.contract]` in `pyproject.toml`.

No version bump. No git tag. No publish.

---

## Example output

```
  feature:contract — splent_feature_notes
  ────────────────────────────────────────────────────

  🔍 Scanning source code…

  Inferred contract:

  [tool.splent.contract.provides]
  routes     = ["/notes", "/notes/new", "/notes/<int:id>"]
  blueprints = ["notes_bp"]
  models     = ["Note"]
  commands   = []
  hooks      = ["layout.sidebar"]
  services   = ["NoteService"]
  docker     = []

  [tool.splent.contract.requires]
  features   = ["auth"]
  env_vars   = ["SECRET_KEY"]

  Changes detected:
    + hooks: layout.sidebar
    + requires.features: auth

  Dry-run — run with --write to update pyproject.toml.
```

After `--write`:

```
  ✅ Contract written to pyproject.toml.
```

---

## What is scanned

| Field | Source |
|-------|--------|
| `provides.routes` | `@<bp>.route(...)` decorators in `routes.py` |
| `provides.blueprints` | Blueprint variable names in `__init__.py` |
| `provides.models` | `class <Name>(db.Model)` in `models.py` |
| `provides.hooks` | `register_template_hook("slot", func)` calls in `hooks.py` |
| `provides.services` | `class <Name>(BaseService)` definitions in `services.py` |
| `provides.docker` | `docker-compose*.yml` files at the feature root |
| `requires.features` | Imports of other `splent_feature_*` packages |
| `requires.env_vars` | `os.getenv(...)` and `os.environ[...]` calls |

---

## When to use it

| Situation | Command |
|-----------|---------|
| You added a new route and want other features to see it | `feature:contract --write` |
| You registered a new hook slot | `feature:contract --write` |
| You added a dependency on another feature | `feature:contract --write` |
| You want to preview the contract before releasing | `feature:contract` (dry-run) |
| You are about to run `feature:diff --all` and want accurate contracts | `feature:contract --write` on each feature |

---

## Requirements

- The feature must be editable (no `@version` suffix). Versioned snapshots are immutable.

---

## See also

- [`feature:release`](/cli/feature/release) — full release pipeline (also infers contract)
- [`feature:diff`](/cli/feature/diff) — compare contracts between features
- [`feature:hooks`](/cli/feature/hooks) — list registered hooks
- [Feature contract](/foundations/sources-of-truth/pyproject#in-a-feature) — contract format reference
