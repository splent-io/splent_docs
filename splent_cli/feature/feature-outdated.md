---
layout: default
title: feature:outdated
parent: Feature Release
grand_parent: SPLENT CLI
permalink: /cli/feature/outdated
nav_order: 4
---

# feature:outdated
{: .no_toc }

Check if any pinned features have newer versions tagged on the git forge.

---

## Usage

```
splent feature:outdated [--upgrade]
```

| Option | Description |
|--------|-------------|
| `--upgrade` | Automatically upgrade all outdated features to their latest version. |

---

## Examples

Check for updates.

```
splent feature:outdated
```

Check and upgrade all at once.

```
splent feature:outdated --upgrade
```

### Example output

```
  feature:outdated

  Checking 6 pinned feature(s) against the forge...

  Feature       Current       Latest        Status
  ------------  ------------  ------------  ------------
  auth          v1.5.0        v1.5.3        ⬆ update
  confirmemail  v1.2.9        v1.2.9        ✔ latest
  profile       v1.5.0        v1.5.2        ⬆ update
  public        v1.5.0        v1.5.2        ⬆ update
  redis         v1.5.0        v1.5.2        ⬆ update
  reset         v1.2.9        v1.2.9        ✔ latest

  4 feature(s) can be updated.

  splent feature:upgrade <feature>            update one
  splent feature:outdated --upgrade           update all
  splent cache:prune                          clean old cached versions
```

---

## Description

Queries the tags API of the configured forge (`git.splent.io` by default) for each pinned feature and compares the current version against the latest available release using proper semver sorting.

Status values.

| Status | Meaning |
|--------|---------|
| `⬆ update` | A newer version is tagged on the forge. |
| `✔ latest` | The pinned version is already the latest. |
| `? unreachable` | Could not read the tags of this feature from the forge (or it has none). |

When `--upgrade` is passed, all outdated features are upgraded by delegating to `feature:upgrade --yes` for each one. A failed upgrade prints `❌ Failed to upgrade <feature>` and the others still go through. The command exits 1 if any of those upgrades fails.

---

## Notes

- Set `SPLENT_FORGE_TOKEN` (or `GITHUB_TOKEN`) to authenticate the forge API calls and avoid anonymous rate limits.
- Only checks pinned features (with `@version`). Editable features are skipped.
- The forge org is always queried in its dash form (`splent-io`), whether the product declares `splent_io/...` or `splent-io/...`.
- To upgrade a single feature, use `feature:upgrade <feature>` directly.

---

## Requirements

- A product must be selected (`SPLENT_APP` set).

---

## Pairs well with

- `feature:upgrade`. Upgrade a single feature.
- `feature:pin`. Pin editable features to their latest cached version.
- `cache:prune`. Clean up old cached versions after upgrading.
- `product:resolve`. Update symlinks after upgrading.
