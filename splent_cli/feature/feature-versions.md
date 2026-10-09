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

List all available versions of a feature from its git tags on the forge and its PyPI releases.

---

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Usage

```
splent feature:versions [<feature_name>] [--forge] [--pypi] [--latest] [--status] [--diff] [--all]
```

| Argument / Option | Description |
|-------------------|-------------|
| `<feature_name>` | Feature name (`splent_feature_auth`) or namespaced form (`splent-io/splent_feature_auth`). A version suffix is ignored if present. Required unless `--all` is used. |
| `--forge` | Show only the forge's git tags. `--github` is the old name of this flag and still works. |
| `--pypi` | Show only PyPI releases. |
| `--latest` | Show only the latest available version from each source. |
| `--status` | Compare the version declared in `pyproject.toml` against the latest tag on the forge. |
| `--diff` | Show versions missing from one source or the other. |
| `--all` | Check all features declared in the active product. |

---

## Examples

### List all versions

```
splent feature:versions splent_feature_auth
```

```
  Versions for splent-io/splent_feature_auth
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

### Show only the latest version (`--latest`)

```
splent feature:versions splent_feature_auth --latest
```

```
  Versions for splent-io/splent_feature_auth
  ──────────────────────────────────────────────────

  Forge:     v1.2.7
  PyPI:      1.2.7
```

### Compare against declared version (`--status`)

Shows the version pinned in `pyproject.toml` and how many tags behind it is.

```
splent feature:versions splent_feature_auth --status
```

```
  Versions for splent-io/splent_feature_auth
  ──────────────────────────────────────────────────

  Declared:    v1.0.2
  Latest (GH): v1.2.7
  Status:      ⚠  4 behind
```

`--status` looks for the feature in `features`, `features_dev` and `features_prod`. A feature the product does not declare shows `Declared:    (not declared)` and `Status:      not declared`. `(editable)` means it is declared without a version.

### Check forge/PyPI sync (`--diff`)

Shows a unified table with all versions from both sources, with arrows and colors indicating the status of each one.

```
splent feature:versions splent_feature_auth --diff
```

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

| Symbol | Meaning |
|--------|---------|
| `↔` green | Version present in both sources, in sync |
| `→` yellow | Tagged on the forge but not published on PyPI |
| `←` yellow | Published on PyPI but no tag on the forge |

{: .note }
`--diff` avoids false positives caused by PyPI CDN caching. If a version appears only as a tag, it is verified directly against the PyPI per-version endpoint before marking it as absent.

### Check all product features (`--all`)

```
splent feature:versions --all
```

```
  Feature                                Declared        Latest (GH)     Status
  ──────────────────────────────────────────────────────────────────────────────
  splent_feature_auth                    v1.0.2          v1.2.7          ⚠  4 behind
  splent_feature_mail                    v0.9.1          v0.9.1          ✔ up to date
  splent_feature_profile                 (editable)      v1.0.0          (editable)

  💡 Set SPLENT_FORGE_TOKEN to avoid rate limits.
```

A feature whose repository is not on the forge (for example an unpushed local feature) shows `(not on forge)` in the Status column, and any other forge error shows `unknown`. The table carries on with the remaining features.

---

## Description

Queries the forge and PyPI independently.

- **Tags**. Paginates through all tags of `<namespace>/<feature_name>` on the configured forge (`git.splent.io` by default), newest first as the forge returns them.
- **PyPI releases**. Fetches `pypi.org/pypi/<feature_name>/json`, newest first.

Version strings are normalised before comparison (leading `v` is stripped), so `v1.2.7` and `1.2.7` are treated as the same version.

`--diff` merges both version lists into a single sorted table and verifies "only tagged" candidates against PyPI's per-version endpoint to avoid false positives caused by CDN caching lag after a fresh release.

`--all` reads the `features` group from the active product's `pyproject.toml` and makes one forge API call per feature.

---

## Notes

- The tags come from the configured forge, and the command authenticates with `SPLENT_FORGE_TOKEN` (`GITHUB_TOKEN` is read as a fallback). Without a token it prints `💡 Set SPLENT_FORGE_TOKEN to avoid rate limits.` and queries anonymously, which works for public repositories.
- `--all` makes one forge request per feature.
- To pin a specific version to the active product, use `feature:attach`.

  ```
  splent feature:attach splent_feature_auth v1.2.7
  ```
