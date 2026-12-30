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

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`feature:outdated` compares every pinned feature of your product with its newest version on the forge.

```bash
splent feature:outdated
```

```
  feature:outdated

  Checking 3 pinned feature(s) against the forge...

  Feature  Current       Latest        Status
  -------  ------------  ------------  ------------
  auth     v1.2.7        v1.2.7        ✔ latest
  notes    v1.2.0        v1.4.0        ⬆ update
  reports  v1.0.0        v1.1.0        ⬆ update

  2 feature(s) can be updated.

  splent feature:upgrade <feature>            update one
  splent feature:outdated --upgrade           update all
  splent cache:prune                          clean old cached versions
```

| Status | Meaning |
|--------|---------|
| `⬆ update` | The forge has a newer tag |
| `✔ latest` | The pinned version is the newest |
| `? unreachable` | The tags could not be read, or there are none |

---

## Upgrading everything that is behind

```bash
splent feature:outdated --upgrade
```

It runs [`feature:upgrade`](/cli/feature/upgrade) `--yes` once with every outdated feature. A planned version can be lower than the newest tag, when the newest does not install with the rest of the product.

---

## Reference

| Option | Description |
|--------|-------------|
| `--upgrade` | Upgrade every outdated feature in one run of `feature:upgrade` |

- It reads `features`, plus `features_dev` or `features_prod` for the current `SPLENT_ENV`. Editable features are not checked.
- With `--upgrade`, it exits 1 and prints `feature:upgrade did not upgrade every feature, see its plan above.` when not all of them moved.
- It needs a selected product (`SPLENT_APP`). Set [the token of each host](/cli/env/tokens#other-hosts) to avoid the anonymous rate limit.

[`feature:versions`](/cli/feature/versions) lists every version of one feature, and [`cache:prune`](/cli/cache/prune) removes the old ones after an upgrade.
