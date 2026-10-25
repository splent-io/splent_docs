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

Lists the versions of a feature, from its git tags on the forge and its releases on PyPI. It also compares them with the version the product pins, and tells which versions one source has and the other lacks.

---

## Example

```bash
splent feature:versions splent_feature_notes
```

```
  Versions for splent-io/splent_feature_notes
  ──────────────────────────────────────────────────

  Forge tags
    v1.2.7
    v1.2.6
    v1.0.4
    v1.0.3
    v1.0.2
    v1.0.0

  PyPI releases
    1.2.7
    1.2.6
    1.0.4
    1.0.3
    1.0.2
    1.0.1

  💡 Set SPLENT_FORGE_TOKEN to avoid rate limits.
```

## Options

| Argument / Option | Description |
|-------------------|-------------|
| `<feature_name>` | `splent_feature_notes` or `splent-io/splent_feature_notes`. A version suffix is ignored. Required unless `--all`. |
| `--forge`, `--github` | Only the forge's git tags. |
| `--pypi` | Only the PyPI releases. |
| `--latest` | Only the latest version of each source. |
| `--status` | Compare the version the product declares with the latest tag. |
| `--diff` | One table of both sources, marking the versions one of them lacks. |
| `--all` | `--status` for every feature in the product's `features` list. |

---

## What it does

It reads the tags of `<namespace>/<feature_name>` on the configured forge (`git.splent.io` by default), every page, newest first, and the releases at `pypi.org/pypi/<feature_name>/json`, newest first. A leading `v` is ignored when comparing, so `v1.2.7` and `1.2.7` are the same version.

### `--latest`

```
  Versions for splent-io/splent_feature_notes
  ──────────────────────────────────────────────────

  Forge:     v1.2.7
  PyPI:      1.2.7
```

### `--status`

```
  Versions for splent-io/splent_feature_notes
  ──────────────────────────────────────────────────

  Declared:    v1.0.2
  Latest (GH): v1.2.7
  Status:      ⚠  4 behind
```

The feature is looked up in `features`, `features_dev` and `features_prod`. One the product does not declare shows `Declared:    (not declared)` and `Status:      not declared`, and `(editable)` means it is declared without a version.

### `--diff`

```
  Version     Forge                 PyPI
  ──────────────────────────────────────────────────────────────────
  v1.2.7      ✔  tagged            ↔   ✔  published
  v1.2.6      ✔  tagged            ↔   ✔  published
  v1.0.4      ✔  tagged            ↔   ✔  published
  v1.0.3      ✔  tagged            ↔   ✔  published
  v1.0.2      ✔  tagged            ↔   ✔  published
  v1.0.1      ✗  no tag            ←   ✔  published
  v1.0.0      ✔  tagged            →   ✗  not published

  ↔  in sync   →  only on the forge   ←  only on PyPI
```

`↔` (green) is in both sources, `→` (yellow) only tagged, `←` (yellow) only on PyPI. A version found only as a tag is checked against PyPI's per-version endpoint before it is marked as missing, since PyPI's CDN can lag right after a release.

### `--all`

```
  Feature                                Declared        Latest (GH)     Status
  ──────────────────────────────────────────────────────────────────────────────
  splent_feature_notes                   v1.0.2          v1.2.7          ⚠  4 behind
  splent_feature_mailer                  v0.9.1          v0.9.1          ✔ up to date
  splent_feature_reports                 (editable)      v1.0.0          (editable)

  💡 Set SPLENT_FORGE_TOKEN to avoid rate limits.
```

It makes one forge request per feature. A repository that is not on the forge, such as an unpushed local feature, shows `(not on forge)`, any other forge error shows `unknown`, and the table goes on.

---

## Requirements

- A selected product, for `--status` and `--all`.
- `SPLENT_FORGE_TOKEN` is optional (`GITHUB_TOKEN` is read as a fallback). Without it the forge is queried anonymously, which works for public repositories, and the command prints `💡 Set SPLENT_FORGE_TOKEN to avoid rate limits.`

## See also

- [`feature:attach`](/cli/feature/attach). Pin a version, as in `splent feature:attach splent_feature_notes v1.2.7`
- [`feature:outdated`](/cli/feature/outdated). Every pinned feature against its latest tag
