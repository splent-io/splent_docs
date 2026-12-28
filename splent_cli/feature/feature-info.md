---
layout: default
title: feature:info
parent: Feature Discovery
grand_parent: SPLENT CLI
permalink: /cli/feature/info
nav_order: 5
---

# feature:info
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`feature:info` shows what a feature provides and needs, without cloning it.

```bash
splent feature:info notes
```

```
  splent-io/splent_feature_notes  v1.4.0  [full]
  ────────────────────────────────────────────────────────────
  Notes owned by their author

  models        Note
  services      NotesService
  routes        /notes
  hooks         layout.authenticated_sidebar

  requires      auth ✔

  used by       notes_tags, reports

  pypi          published (latest 1.4.0)
  origin        git.splent.io/splent-io/splent_feature_notes
  repo          https://git.splent.io/splent-io/splent_feature_notes

  source: cache

  install with: splent feature:install splent-io/splent_feature_notes
```

`✔` and `✗ missing` say whether your selected product has each requirement. When it already has the feature, the header says `● installed`.

---

## Where the data comes from

1. The marketplace index, `.splent_cache/marketplace/index.json`, or `SPLENT_INDEX_URL` when there is no local copy.
2. When the index does not list the feature, its `pyproject.toml` on the forge at the latest tag. The card then ends with `source: <forge host> (live)`.

---

## Reference

| Argument or option | Description |
|--------------------|-------------|
| `FEATURE_REF` | `notes`, `splent_feature_notes` or `splent-io/splent_feature_notes`. On the forge, a name without organization is looked up under `SPLENT_DEFAULT_ORG`, or `splent-io` |
| `--refresh` | Fetch the index from `SPLENT_INDEX_URL` again |
| `--json` | Print the whole index entry as JSON |

It exits 1 with `Feature '<name>' not found.` when neither the index nor the forge has it. Check the name and organization, or build an index with [`marketplace:index`](/cli/marketplace/index).

To find features, use [`marketplace:search`](/cli/marketplace/search).
