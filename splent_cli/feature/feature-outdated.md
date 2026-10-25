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

Compares every pinned feature of the active product with the newest version tagged on the forge. With `--upgrade` it hands the outdated ones to [`feature:upgrade`](/cli/feature/upgrade).

---

## Example

```bash
splent feature:outdated
splent feature:outdated --upgrade
```

```
  feature:outdated

  Checking 6 pinned feature(s) against the forge...

  Feature       Current       Latest        Status
  ------------  ------------  ------------  ------------
  cache         v1.5.0        v1.5.2        ⬆ update
  digest        v1.2.9        v1.2.9        ✔ latest
  followers     v1.2.9        v1.2.9        ✔ latest
  landing       v1.5.0        v1.5.2        ⬆ update
  notes         v1.5.0        v1.5.3        ⬆ update
  reports       v1.5.0        v1.5.2        ⬆ update

  4 feature(s) can be updated.

  splent feature:upgrade <feature>            update one
  splent feature:outdated --upgrade           update all
  splent cache:prune                          clean old cached versions
```

| Status | Meaning |
|--------|---------|
| `⬆ update` | The forge has a newer tag |
| `✔ latest` | The pinned version is the newest |
| `? unreachable` | The tags could not be read, or there are none |

## Options

| Option | Description |
|--------|-------------|
| `--upgrade` | Upgrade every outdated feature in one run of `feature:upgrade`, to the newest versions that install together. |

---

## What it does

1. **Reads the tags** of each pinned feature (with `@version`) from the configured forge (`git.splent.io` by default). The organization is always asked in its dash form (`splent-io`), whatever spelling the product uses. Editable features are skipped.
2. **Compares** the pinned version with the newest tag, sorted as semver.
3. **With `--upgrade`**, runs `feature:upgrade <feature>... --yes` on the outdated features, with the same CLI. pip resolves them as one set with the rest of the product, so the planned versions can be lower than the newest tags. The plan, the migrations and the validation are those of [`feature:upgrade`](/cli/feature/upgrade). When not every feature is upgraded, it prints `feature:upgrade did not upgrade every feature, see its plan above.` and exits 1.

---

## Requirements

- A selected product (`SPLENT_APP`).
- `SPLENT_FORGE_TOKEN` (or `GITHUB_TOKEN`) is optional and avoids the anonymous rate limit.

## See also

- [`feature:upgrade`](/cli/feature/upgrade). Upgrade one feature, several, or the whole product
- [`feature:pin`](/cli/feature/pin). Pin editable features to their newest cached version
- [`cache:prune`](/cli/cache/prune). Remove old cached versions after upgrading
