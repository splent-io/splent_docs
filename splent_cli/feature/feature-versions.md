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

## Introduction

`feature:versions` lists the released versions of a feature, from its tags on the forge and its releases on PyPI. Use it to pick a version to pin, or to see whether your product is behind.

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

Both lists are newest first. Pass `--forge` or `--pypi` to see only one of them.

---

## Seeing only the latest

```bash
splent feature:versions splent_feature_notes --latest
```

```
  Forge:     v1.4.0
  PyPI:      1.4.0
```

---

## Checking the version your product pins

```bash
splent feature:versions splent_feature_notes --status
```

```
  Declared:    v1.2.0
  Latest (GH): v1.4.0
  Status:      ⚠  2 behind
```

The feature is looked up in `features`, `features_dev` and `features_prod` of the selected product. `(editable)` means it is declared without a version, and `not declared` that the product does not have it.

---

## Checking every feature at once

```bash
splent feature:versions --all
```

```
  Feature                               Declared      Latest (GH)   Status
  ──────────────────────────────────────────────────────────────────────────────────────
  splent_feature_auth                   v1.2.7        v1.2.7        ✔ up to date
  splent_feature_notes                  v1.2.0        v1.4.0        ⚠  2 behind
  splent_feature_reports                (editable)    v1.0.0        (editable)
```

`--all` checks every entry of the product's `features` list, with one forge request each. A repository the forge does not have, such as an unpushed local feature, shows `(not on forge)` and the table goes on.

---

## Finding a version one source lacks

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

Use it after a release to check that the upload reached PyPI. A version found only as a tag is checked once more against PyPI's page for that version, since PyPI's main listing can lag right after a release. A leading `v` is ignored, so `v1.4.0` and `1.4.0` are the same version.

---

## Reference

| Argument or option | Description |
|--------------------|-------------|
| `FEATURE_IDENTIFIER` | `splent_feature_notes` or `splent-io/splent_feature_notes`. A `@version` suffix is ignored. Required unless you pass `--all` |
| `--forge`, `--github` | Only the forge tags |
| `--pypi` | Only the PyPI releases |
| `--latest` | Only the newest version of each source |
| `--status` | Compare the version the product declares with the newest tag |
| `--diff` | One table of both sources, marking what one of them lacks |
| `--all` | The status of every feature in the product's `features` list |

`--status` and `--all` read the selected product (`SPLENT_APP`). `--all` exits 1 when there is none.

| Message | What to do |
|---------|------------|
| `Forge API rate limit or access denied (HTTP 403).` | Set `SPLENT_FORGE_TOKEN`, or `GITHUB_TOKEN`. Without one the forge is asked anonymously |
| `Cannot pass a feature name with --all.` | Drop the name, or drop `--all` |
| `No features found. Make sure a product is selected and pyproject.toml exists.` | Select a product with [`product:select`](/cli/product/select) |

---

## See also

- [`feature:attach`](/cli/feature/attach) pins a version you picked.
- [`feature:outdated`](/cli/feature/outdated) checks every pinned feature against its newest tag.
