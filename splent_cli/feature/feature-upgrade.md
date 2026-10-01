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

Upgrade declared features to the latest version tagged on the git forge.

---

## Usage

```
splent feature:upgrade [<feature_name>] [--yes]
```

| Argument / Option | Description |
|-------------------|-------------|
| `<feature_name>` | Optional. Upgrade only this feature (e.g. `splent_feature_auth`). If omitted, all declared features are checked. |
| `--yes` | Skip the confirmation prompt. |

### Examples

Check and upgrade all declared features.

```
splent feature:upgrade
```

Upgrade a specific feature.

```
splent feature:upgrade splent_feature_auth
```

Non-interactive upgrade (CI/scripts).

```
splent feature:upgrade --yes
```

### Example output

```
  Checking latest versions on GitHub...

  Features to upgrade (2):

    splent_io/splent_feature_auth    v1.0.2 → v1.2.7
    splent_io/splent_feature_mail    editable → v0.9.1

  Proceed with upgrade? [y/N]: y

  ⬇️  Cloning splent_io/splent_feature_auth@v1.2.7...
  ✔  splent_io/splent_feature_auth → v1.2.7
  ✔  splent_io/splent_feature_mail → v0.9.1

  Done. Run 'splent product:resolve' to reinstall pip dependencies.
```

---

## Description

Queries the tags API of the configured forge (`git.splent.io` by default) to find the latest tag for each declared feature, then upgrades any that are behind.

1. Reads the first page of the repository's tags and takes the highest semver tag.
2. Clones the new version into `.splent_cache` if not already present.
3. Updates the version reference in `pyproject.toml` (`name@old_ver` → `name@new_ver`).
4. Replaces the symlink in `{product}/features/{namespace}/` to point to the new cached version.

Features declared without a version (editable) are always offered for upgrade to the latest tagged release.

A feature whose tags cannot be read is reported under `⚠  Could not check ...` and left alone, never reported as up to date. A feature whose lifecycle state does not allow an upgrade (for example, one with applied migrations) is skipped with the guard's message.

After upgrading, run `splent product:resolve` to reinstall pip dependencies with the new versions.

---

## Notes

- This command authenticates with `GITHUB_TOKEN` only (it does not read `SPLENT_FORGE_TOKEN`); without it the tags are read anonymously, and it ends with `💡 Set GITHUB_TOKEN to avoid rate limits.`
- The progress line still reads *Checking latest versions on GitHub...* whatever the forge is.
- To check what versions are available without upgrading, use `feature:outdated`.
- To upgrade all outdated features at once, use `feature:outdated --upgrade`.
- To pin a specific version (not the latest), use `feature:attach` instead.

---

## Pairs well with

- `feature:outdated`. Check for newer versions across all pinned features.
- `feature:outdated --upgrade`. Upgrade all outdated features at once.
- `product:resolve`. Reinstalls pip dependencies after an upgrade.
- `feature:pull`. Keeps editable features up to date via `git pull`.
