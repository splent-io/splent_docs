---
layout: default
title: feature:contract
parent: Feature Contracts & Hooks
grand_parent: SPLENT CLI
permalink: /cli/feature/contract
nav_order: 1
---

# feature:contract
{: .no_toc }

Infer the feature contract from source code at any time. No release required.
{: .fs-4 .fw-300 }

---

## Usage

```
splent feature:contract <feature_ref> [--write]
```

---

## Examples

Preview what the contract would look like (dry-run).

```
splent feature:contract splent_feature_notes
```

With org and version.

```
splent feature:contract splent-io/splent_feature_auth@v1.2.7
```

Without version (falls back to the last `splent_feature_auth@*` directory in the cache, in name order, which is not always the highest semver).

```
splent feature:contract splent_feature_auth
```

Infer and write to `pyproject.toml`.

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

`feature:contract` scans a feature's source code and infers its contract. It uses the same logic as `feature:release`, but is available **independently at any point**.

The command does the following.

1. Scans the feature source code (routes, models, hooks, services, imports, env vars), leaving its tests out.
2. Shows the full inferred contract.
3. Highlights any differences from what is currently written in `pyproject.toml`.
4. If `--write` is passed, rewrites `[tool.splent.contract]` in `pyproject.toml`.

No version bump. No git tag. No publish.

{: .note }
After writing the contract, the command checks if `config.py` is missing or stale and offers to run `feature:inject-config` to regenerate it. Missing variables are detected whatever style `config.py` reads them in (`os.getenv`, `os.environ.get` or `os.environ[...]`). A hand-written `config.py` is not offered for regeneration, because that would discard whatever else it does. The command names the missing variables and suggests adding them by hand or running `feature:inject-config <feature> --force`. On every run it also reports settings the feature reads with `os.getenv` but does not declare under `[tool.splent.config]` (credentials and framework variables such as `SPLENT_APP` are not reported).

Entries you list under `requires.features_manual` and `provides.routes_manual` are merged into the inferred `requires.features` and `provides.routes`, for dependencies and routes a source scan cannot see. A feature that gates its views only with the framework's `role_required` imports nothing from auth, yet needs the `role` that auth gives every account, so it lists `auth` under `requires.features_manual`.

A rewrite keeps what you wrote by hand in the contract (its `description`, `env`, `category`, `tags` and the two `_manual` lists) and every section below it that the contract does not own, such as `[tool.splent.config]`. Preserved values may contain any character, quotes and backslashes included, and are written back escaped. If `pyproject.toml` is not valid TOML, the command stops with exit code 1 after the source scan. It shows no diff and writes nothing.

```
Error: pyproject.toml is not valid TOML (<path>):
  <error>
```

`feature:release` and the stale-contract refresh offered by `feature:xray` and `export:puml` refuse the same file with a different message, `<path> is not valid TOML (<error>), so the contract was not rewritten. Fix the file and run the command again.`

### Writing to a cached copy

`--write` refuses a feature that resolves to a copy in `.splent_cache`, either a pinned `name@version` snapshot or a legacy unversioned clone. Products use those copies as fetched, so they are not edited in place. The command exits 1 with this message.

```
❌ <dir> is a copy in .splent_cache, which products use as fetched and which is not edited in place.
   Run 'splent feature:unlock <name>' to create an editable copy at the workspace root, then write its contract there.
```

The dry run still works on cached copies. A write that fails for another reason prints `❌ Could not write <path>: <error>` and exits 1.

### Feature resolution

The command accepts features in multiple formats.

| Input | Resolves to |
|-------|-------------|
| `splent_feature_notes` | The editable feature at the workspace root, `<workspace>/splent_feature_notes/`, when it exists |
| `splent_feature_auth` | Otherwise a cached copy, `.splent_cache/features/splent_io/splent_feature_auth/`, or the last `splent_feature_auth@*` directory in name order (read-only for `--write`) |
| `splent-io/splent_feature_auth` | Same, with explicit org (read-only for `--write` when it resolves to the cache) |
| `splent-io/splent_feature_auth@v1.2.7` | Workspace root first, then that exact version in the cache (read-only for `--write` when it resolves to the cache) |

### Shared logic with feature:release

`feature:release` delegates contract updates to the same `update_contract()` function used by this command. This ensures contracts are always inferred consistently, whether during development or at release time.

---

## Example output

This is the dry run for the notes feature, whose contract is current.

```
  feature:contract — splent_feature_notes
  ────────────────────────────────────────────────────────────
  🔍 Scanning source code…
  Inferred contract:

  [tool.splent.contract]
  archetype  = "full"

  [tool.splent.contract.provides]
  routes     = ["/notes", "/notes/<int:note_id>/delete"]
  blueprints = ["notes_bp"]
  models     = ["Notes"]
  commands   = []
  hooks      = ["layout.authenticated_sidebar"]
  services   = ["NotesService"]
  signals    = []
  translations = []
  docker     = []

  [tool.splent.contract.requires]
  features   = ["auth"]
  features_optional = []
  env_vars   = []
  signals    = []

  [tool.splent.contract.extensible]
  services   = ["NotesService"]
  templates  = ["hooks/notes_sidebar.html", "notes/index.html"]
  models     = ["Notes"]
  hooks      = ["layout.authenticated_sidebar"]
  routes     = True

  ✅ Contract is already up to date.
```

With `--write`, an up-to-date contract is not rewritten, but the command records
the check, so `feature:xray` does not offer to refresh it afterwards. That offer
appears when a source file (`.py` or `.html` outside `tests/` and `migrations/`)
is newer than `pyproject.toml`.

When changes are detected, the output lists them after the inferred contract. Here the source gained a blueprint variable and now allows its routes to be extended.

```
  Changes detected:
      ~ extensible.routes: False → True
      + blueprints: notes_bp

  Dry-run — run with --write to update pyproject.toml.
```

With `--write` the last line becomes `✅ Contract written to pyproject.toml.`

---

## What is scanned

| Field | Source |
|-------|--------|
| `provides.routes` | `@<bp>.route(...)` decorators in `routes.py` |
| `provides.blueprints` | Variables assigned a `BaseBlueprint(...)`, `Blueprint(...)` or `create_blueprint(...)` call in `__init__.py` |
| `provides.models` | `class <Name>(db.Model)` in `models.py` |
| `provides.commands` | `@click.command("name")` decorators in `commands.py` |
| `provides.commands_help` | For each of those commands, its usage and a one line description, read from `commands.py` without importing it. The usage lists the `@click.argument` names in the order they are declared, in click's uppercase (`[NAME]` when optional, `NAME...` for `nargs=-1`), followed by `[OPTIONS]` when the command has any `@click.option`. The description is the first line of `short_help`, of `help`, or of the docstring, in that order. It is written as the table `[tool.splent.contract.provides.commands_help]`, and the marketplace shows it next to each command |
| `provides.hooks` | `register_template_hook("slot", func)` calls in `hooks.py` |
| `provides.services` | `class <Name>(BaseService)` definitions in `services.py`, plus every name registered with `register_service(app, "<Name>", ...)` in `__init__.py` |
| `provides.docker` | `docker-compose*.yml` and `docker-compose*.yaml` files in the feature's `docker/` directory |
| `provides.signals` | `define_signal()` calls in `signals.py` |
| `provides.translations` | Locale directories in `translations/` |
| `requires.features` | `import` / `from` statements referencing other `splent_feature_*` packages (comments and docstrings are ignored); `service_proxy("<Service>")` calls, resolved to the feature that registers that service; `ForeignKey("<table>.<column>")` targets in `models.py`, resolved to the feature whose model owns that table |
| `requires.features_optional` | `service_proxy("<Service>")` calls used only inside a `try:` block that tolerates the service being absent, resolved the same way. The dependency is soft (see [Optional service use](#optional-service-use)) |
| `requires.env_vars` | `os.getenv(...)` and `os.environ[...]` calls |
| `requires.signals` | `connect_signal()` calls in `signals.py` |

A `service_proxy` or `ForeignKey` target becomes a dependency only when exactly one feature in reach (workspace root or `.splent_cache`) provides that service or table. A name two features provide is dropped rather than guessed.

`requires.features`, `requires.features_optional` and `requires.env_vars` come from the feature's own code only. Every `.py` file under a `tests/` directory is left out, so a test that imports another feature to build its scenario (auth's tests create an account that owns an SPL with `spl_registry`) does not make that feature a requirement. A real dependency that no import shows belongs in `requires.features_manual`, which every rewrite keeps.

### Optional service use
{: #optional-service-use }

`service_proxy` returns a lazy proxy. Creating it never fails. Using it looks the service up, and an absent service raises `KeyError` there. A use counts as optional only inside a `try:` whose handler catches that error and does not raise again.

- A bare `except:`, `except Exception`, `except BaseException`, `except LookupError` and `except KeyError` tolerate it, alone or in a tuple.
- `except ValueError`, a `try:` with only `finally:`, and a handler that ends with `raise` (`raise`, `raise e` or `raise OtherError(...) from e`) tolerate nothing, so the use is a hard requirement.
- For a proxy bound to a name (`team = service_proxy("TeamService")`), each use of the name decides. `team is None` and `team is not None` compare identities and never look the service up, so they are not uses. `if team:` does look it up, so it is one.
- One hard use anywhere makes the service required, whatever the other uses are.

`splent_feature_editions` reaches `TeamService` only inside such blocks, after a `team is not None` check, so its contract lists `team` under `features_optional`.

---

## When to use it

| Situation | Command |
|-----------|---------|
| You added a new route and want other features to see it | `feature:contract --write` |
| You registered a new hook slot | `feature:contract --write` |
| You added a dependency on another feature | `feature:contract --write` |
| You want to preview the contract before releasing | `feature:contract` (dry-run) |
| You are about to run `product:validate` and want accurate contracts | `feature:contract --write` on each feature |

---

## Requirements

- A product must be selected (`SPLENT_APP` set).
- The feature must exist at the workspace root (editable) or in `.splent_cache/features/` (cloned or synced). Otherwise the command stops and suggests `splent feature:clone`.

---

## See also

- [`feature:release`](/cli/feature/release). Full release pipeline (delegates to `update_contract()`)
- [`product:validate`](/cli/product/validate). Compare contracts between features
- [`feature:hooks`](/cli/feature/hooks). List registered hooks
- [`export:puml`](/cli/export/puml). Generate diagrams from contracts
- [Feature contract](/foundations/sources-of-truth/pyproject#in-a-feature). Contract format reference
