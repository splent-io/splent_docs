---
layout: default
title: feature:upgrade
parent: Feature Release
grand_parent: SPLENT CLI
permalink: /cli/feature/upgrade
nav_order: 2
---

# feature:upgrade
{: .no_toc }

Upgrade the active product's features to the newest versions that install together.

---

## Usage

```
splent feature:upgrade [FEATURE]... [--dry-run] [--yes]
```

| Argument / Option | Description |
|-------------------|-------------|
| `FEATURE` | Optional, one or more. Upgrade only these features (`splent_feature_auth`, the short name `auth`, or `splent-io/splent_feature_auth`). The others stay at their pins. If omitted, every pinned feature is planned. |
| `--dry-run` | Print the plan and change nothing. |
| `--yes` | Skip the confirmation prompt. |

The command needs an active product (`SPLENT_APP`). It reads every list, `features`, `features_dev` and `features_prod`. Naming a feature that none of them declares prints `'<name>' is not declared in this product.` and exits 1. A `SPLENT_APP` that names no folder of the workspace prints `There is no product <name> in <workspace>.` and exits 1.

### Examples

See what an upgrade of the whole product would do.

```
splent feature:upgrade --dry-run
```

Upgrade every pinned feature, after confirming the plan.

```
splent feature:upgrade
```

Upgrade two features and keep the rest where they are.

```
splent feature:upgrade auth mail
```

Pin an editable feature to its newest release.

```
splent feature:upgrade events
```

Non-interactive upgrade (CI and scripts).

```
splent feature:upgrade --yes
```

### Example output

```
  feature:upgrade  splent_marketplace_app

  Reading 4 features from the forge and from PyPI...
  Asking pip for the newest versions that install together, with splent_framework and splent_cli==1.27.1...

    Feature             Pinned   Planned
    theme               v0.10.0  v0.12.1  upgrade
    auth                v1.6.2   v1.18.0  upgrade, adds 1 migration
    admin               v1.0.2   v1.5.0   upgrade
    configurator        v0.1.3   v0.1.3   up to date

  Migrations db:upgrade will apply
    auth  auth0002_role  Add role to user (shared authorization vocabulary for role_required).

  pip resolves these 4 features together with splent_framework 1.17.0 and splent_cli 1.27.1.
  3 features to upgrade.

  Upgrade 3 features as planned? [y/N]: y

  Applying
    cache    cloning splent_io/splent_feature_auth@v1.18.0
    pin      theme v0.10.0 to v0.12.1
    pin      auth v1.6.2 to v1.18.0
    pin      admin v1.0.2 to v1.5.0
  pyproject.toml pins the new versions. Its comments and layout are untouched.

  Validating the product
    config      passed
    compat      passed
    refinement  passed

  Next steps
    splent product:derive    installs the new versions and restarts the product
    splent product:resolve   only refreshes the cache and the links
    splent db:upgrade        applies the 1 new migration listed above
```

---

## Description

A product is a set. Its versions have to install together, with the framework and the CLI the production image installs, and an upgrade must never leave a database at a migration the new code does not know. `feature:upgrade` plans first and applies only a plan that holds.

### The plan comes from pip

The command asks pip's own resolver, against PyPI, which versions install together (`pip install --dry-run --ignore-installed --report`, nothing is installed). It asks for

- every feature being upgraded at or above its pin, never below,
- every other feature at exactly its pin, when you name only some features,
- the framework range the product declares, and
- the newest `splent_cli` on PyPI, which is what the production image installs.

The features are asked for by their PyPI name, the one in `[tool.splent.distributions]` when the product records one. What pip resolves is the plan. When pip finds no set, the command prints `pip could not resolve the set. This is what it said.` followed by pip's explanation, then `Nothing was changed.`, and exits 1.

The plan also says when it does not take the newest tag on the forge. A tag that PyPI does not serve is noted as `v1.19.0 is tagged on the forge and not on PyPI, so a production image could only get it through the git fallback.` and pip takes the newest version PyPI does serve. A version that does not install with the rest is noted as such. A version that PyPI serves and the forge has not tagged is refused, because the development cache is cloned from the tag.

Features pip cannot check are listed and stay as they are. That covers a feature PyPI does not serve (`is not on PyPI`), one whose pin PyPI does not serve, and one PyPI could not be read for. PyPI is asked again once after a rate limit (HTTP 429) or a server error, and a feature that still fails is reported with the reason, as in `Could not check 1 feature on PyPI (redis, HTTP 429).` A feature pinned differently in two lists, for example v1.0.0 in `features` and v1.2.0 in `features_prod`, is not upgraded either, because which pin to start from would be a guess. Make the pins agree and run the command again.

pip has to be installed in the Python the CLI runs on. A CLI installed with uv may not have it, and the command then says so and how to add it, before reading anything.

### Every upgrade continues the migration history

The new version must ship every migration revision of the pinned version, each with the same parent. One that drops a revision or gives it another parent rewrote history, so a database migrated with the old version would point at revisions the new code does not have. That feature is refused with a sentence that names the revisions, it stays at its pin, and pip is asked again with it held there, so the rest of the plan still installs together.

The plan lists the migrations each upgrade adds, under `Migrations db:upgrade will apply`, because `db:upgrade` runs them next. The migrations are read from the cache when the version is there, otherwise from the wheel PyPI serves, otherwise from the tag cloned into a temporary directory. A dry run writes nothing, not even to `.splent_cache`.

Because continuity is what protects the database, a feature in the lifecycle state *migrated* can be upgraded when its history continues. The state no longer blocks the command.

### Editable features stay editable unless you name them

Pinning an editable feature to a release drops whatever its copy in the workspace has that the release does not. So an upgrade of the whole product leaves editable features alone and lists them under `Editable, left as they are`.

Name an editable feature to pin it. The command then reads the copy's git history, without fetching anything, and pins it only when the copy has no commits after the release tag and no uncommitted changes. Otherwise the feature is refused, as in

```
  Not upgraded
    events  the editable copy has 2 commits after v0.3.0 that no release has. Pinning it to v0.3.0 would drop them, so it stays editable. Release them first with splent feature:release.
```

A copy that is not a git checkout, or whose history does not have the tag (`git fetch --tags` in the copy brings it), is refused too, since what pinning would drop cannot be told. Migrations the copy has and the release does not are refused the same way as for a pinned feature. A pinned editable feature reads `pin to release` in the plan, not `upgrade`.

### Applying changes only the pins

Applying is all or nothing. The new versions are cloned into `.splent_cache` first. If one cannot be fetched, the command prints `Nothing in the product was changed.` and exits 1. Then `pyproject.toml` is edited in place, line by line. Only the characters of each pin change, so comments, order, layout and quote style stay as they were, and the same text anywhere else in the file is left alone. The edited file is parsed again and compared with what was planned before it is written. Last, the symlinks in `{product}/features/{namespace}/` move to the new versions, and the manifest records each new version as *declared* until the product installs it.

### Validation and next steps

After applying, the command runs the product-scoped phases of `product:validate` (config, compat and refinement) and prints one line for each. A phase that fails shows its problems, and the command ends with `The upgrade is applied and the product does not validate.` and exits 1. Nothing is rolled back, so fix what it reports or restore the previous pins.

Then it prints the next steps. `splent product:derive` installs the new versions and restarts the product, `splent product:resolve` only refreshes the cache and the links, and `splent db:upgrade` applies the migrations the plan listed.

Read the migrations the plan lists before running `db:upgrade`. Some need a decision from the product first. `auth0002_role`, in the example above, stops on a database with several accounts until the product declares `AUTH_MIGRATION_LEGACY_ROLE`. See [A migration that needs a decision](/cli/database/upgrade#a-migration-that-needs-a-decision).

### Exit codes

The command exits 1 when pip cannot resolve the set, when applying fails, when a feature was refused (continuity, unreleased work in an editable copy, or differing pins), or when validation fails. A dry run exits 0 unless pip cannot resolve the set.

---

## Notes

- The forge is read with `SPLENT_FORGE_TOKEN` (`GITHUB_TOKEN` is read as a fallback). A rate limit on the forge is reported as `The forge rate limit stopped the check of <repo> (HTTP 403).` with the variable that raises it.
- pip resolves with the Python and the platform the CLI runs on. The production image is Linux, so only a dependency with platform markers could resolve differently there.
- To check what versions are available without planning an upgrade, use `feature:outdated`.
- To pin a specific version (not the newest), use `feature:attach` instead.

---

## Pairs well with

- `feature:outdated`. Check for newer versions across all pinned features.
- `feature:outdated --upgrade`. Upgrade all outdated features in one run of this command.
- `product:derive`. Installs the new versions after an upgrade.
- `db:upgrade`. Applies the migrations the plan listed.
- `feature:pull`. Keeps editable features up to date via `git pull`.
