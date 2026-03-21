---
layout: default
title: feature:upgrade
parent: Working with features
grand_parent: SPLENT CLI
permalink: /cli/feature/upgrade
nav_order: 17
---

# feature:upgrade
{: .no_toc }

Upgrade declared features to the latest version available in the local cache.

---

## Usage

```
splent feature:upgrade [FEATURE_REF] [--yes]
```

| Argument / Option | Description |
|-------------------|-------------|
| `FEATURE_REF` | Optional. Upgrade only this feature (e.g. `splent_feature_auth`). If omitted, all declared features are checked. |
| `--yes` | Skip the confirmation prompt. |

### Examples

Check and upgrade all declared features:

```
splent feature:upgrade
```

Upgrade a specific feature:

```
splent feature:upgrade splent_feature_auth
```

Non-interactive upgrade (CI/scripts):

```
splent feature:upgrade --yes
```

### Example output

```
Features to upgrade (2):

  splent_io/splent_feature_auth    v1.0.0 → v1.2.0
  splent_io/splent_feature_mail    editable → v0.9.1

Proceed with upgrade? [y/N]: y
  ✔ splent_io/splent_feature_auth → v1.2.0
  ✔ splent_io/splent_feature_mail → v0.9.1

Done. Run 'splent product:sync' if any feature was missing from cache.
```

---

## Description

Reads the features declared in the active product's `pyproject.toml` (`[project.optional-dependencies].features`) and compares each one against the versions present in `.splent_cache/features/`. If a newer version exists in the cache it is listed as an upgrade candidate.

For each confirmed upgrade the command:

1. Clones the new version from GitHub if it is not already in the cache.
2. Updates the version reference in `pyproject.toml` (`name@old_ver` → `name@new_ver`).
3. Replaces the symlink in `{product}/features/{namespace}/` to point to the new cached version.

Features pinned to a specific version (`name@v1.0.0`) are upgraded only if a strictly newer version exists in the cache. Features declared without a version (editable) are always offered for upgrade to the latest cached version.

{: .note }
`feature:upgrade` only promotes to versions already in the cache. To download newer versions from GitHub first, run `feature:add` with the desired version or pull the latest tags manually.

---

## Pairs well with

- `cache:outdated` — shows which products are behind without making any changes.
- `product:sync` — re-installs pip dependencies after an upgrade.
- `feature:pull` — keeps editable features up to date via `git pull`.
