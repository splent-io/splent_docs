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

## Introduction

`feature:info` shows a feature's contract card without cloning it. Use it to see what a feature provides and needs before you install it.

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
  repo          https://git.splent.io/splent-io/splent_feature_notes

  source: cache

  install with: splent feature:install splent-io/splent_feature_notes
```

Each required feature is marked `✔` when your selected product has it and `✗ missing` when it does not. When the product already has the feature itself, the header says `● installed` and the install line is left out.

---

## Naming the feature

```bash
splent feature:info notes
splent feature:info splent_feature_notes
splent feature:info splent-io/splent_feature_notes
```

A short name, the package name or `org/repo` all work. Either spelling of the organisation, `splent-io` or `splent_io`, finds the same entry.

---

## Where the data comes from

The card is read from the marketplace index, `.splent_cache/marketplace/index.json`, or from `SPLENT_INDEX_URL` when there is no local copy. `--refresh` fetches the index from `SPLENT_INDEX_URL` again first.

When the index does not list the feature, it reads the feature's `pyproject.toml` on the forge at its latest released tag. A bare name is looked up under `SPLENT_DEFAULT_ORG`, or `splent-io`. The card then ends with `source: <forge host> (live)`.

---

## Getting the raw entry

```bash
splent feature:info notes --json
```

`--json` prints the whole index entry, ready for `jq` or a script.

---

## Reference

| Argument or option | Description |
|--------------------|-------------|
| `FEATURE_REF` | A short name, the package name or `org/repo` |
| `--refresh` | Fetch the index from `SPLENT_INDEX_URL` again |
| `--json` | Print the raw entry as JSON |

| The card shows | From the contract |
|----------------|-------------------|
| Description, archetype, category, tags | The descriptive fields |
| `models`, `services`, `routes`, `hooks`, `signals`, `commands`, `translations`, `docker` | What it provides |
| `requires`, `env vars`, `config keys`, `needs signals`, `transitively` | What it needs, with the full dependency chain when the index has it |
| `used by`, `refines`, `pypi`, `repo` | Who depends on it, what it refines, and where it is published |

It exits 1 with `Feature '<name>' not found.` when neither the index nor the forge has it. Check the name and organisation, or build an index with [`marketplace:index`](/cli/marketplace/index).

---

## See also

- [`marketplace:search`](/cli/marketplace/search) finds features to look at.
- [`feature:install`](/cli/feature/install) installs one.
