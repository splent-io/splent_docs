---
layout: default
title: feature:versions
parent: Feature Discovery
grand_parent: SPLENT CLI
permalink: /cli/feature/versions
nav_order: 5
---

# feature:versions
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`feature:versions` lists the versions of a feature, from its tags on the forge and its releases on PyPI, newest first.

```bash
splent feature:versions splent_feature_notes
```

```
  Versions for splent-io/splent_feature_notes
  ──────────────────────────────────────────────────

  Forge tags
    v1.4.0
    v1.3.0
    v1.2.0

  PyPI releases
    1.4.0
    1.3.0
    1.2.0
```

| Option | What it shows |
|--------|---------------|
| `--forge` | Only the forge tags |
| `--pypi` | Only the PyPI releases |
| `--latest` | Only the newest version of each source |
| [`--status`](#status) | The version your product declares against the newest tag |
| [`--all`](#status), without a feature | The same for every feature of the product's `features` list |
| [`--diff`](#diff) | The versions one of the sources lacks |

The feature is `splent_feature_notes` or `splent-io/splent_feature_notes`. A `@version` suffix is ignored.

---

## Checking what your product pins
{: #status }

```bash
splent feature:versions splent_feature_notes --status
```

```
  Declared:    v1.2.0
  Latest tag:  v1.4.0
  Status:      ⚠  2 behind
```

```bash
splent feature:versions --all
```

```
  Feature                               Declared      Latest tag    Status
  ──────────────────────────────────────────────────────────────────────────────────────
  splent_feature_accounts               v1.2.7        v1.2.7        ✔ up to date
  splent_feature_notes                  v1.2.0        v1.4.0        ⚠  2 behind
  splent_feature_reports                (editable)    v1.0.0        (editable)
```

`(editable)` means it is declared without a version, and `(not on forge)` that the forge has no such repository.

`--status` looks in `features`, `features_dev` and `features_prod`. `--all` looks only in `features`. Both read the selected product (`SPLENT_APP`), and `--all` exits 1 when there is none.

---

## Finding a version one source lacks
{: #diff }

```bash
splent feature:versions splent_feature_notes --diff
```

```
  Version     Forge                PyPI
  ────────────────────────────────────────────────────
  v1.4.0      ✔  tagged         ↔  ✔  published
  v1.3.0      ✔  tagged         ↔  ✔  published
  v1.2.0      ✔  tagged         →  ✗  not published
  v1.1.0      ✗  no tag         ←  ✔  published

  ↔  in sync   →  only on the forge   ←  only on PyPI
```

Use it after a release to check that the upload reached PyPI. An asterisk after `published` means PyPI has the version and its listing does not show it yet.

---

## Messages

| Message | What to do |
|---------|------------|
| `... API rate limit or access denied (HTTP 403).` | Set [the token of its host](/cli/env/tokens#other-hosts) |
| `Cannot pass a feature name with --all.` | Drop the name, or drop `--all` |
| `No features found. Make sure a product is selected and pyproject.toml exists.` | Select a product with [`product:select`](/cli/product/select) |

---

## See also

- [`feature:attach`](/cli/feature/attach) pins a version you picked.
- [`feature:outdated`](/cli/feature/outdated) checks every pinned feature against its newest tag.
