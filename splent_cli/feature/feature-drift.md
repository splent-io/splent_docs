---
layout: default
title: feature:drift
parent: Feature Development
grand_parent: SPLENT CLI
permalink: /cli/feature/drift
nav_order: 7
---

# feature:drift
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`feature:drift` shows which scaffold files of your feature differ from the templates of your CLI. It changes nothing. Run it after you update the CLI, then apply the changes with [`feature:sync-template`](/cli/feature/sync-template).

```bash
splent feature:drift notes
```

```
  Drift report for splent_io/splent_feature_notes   (generated with CLI v1.0.0, current CLI v1.2.1)
  ────────────────────────────────────────────────────────────────────────
  /workspace/splent_feature_notes

  scaffold files  [SPLENT-owned, safe to update]
    .gitignore                                         ✔  up to date
    MANIFEST.in                                        ✔  up to date
    webpack.config.js                                  ⚠  3 line(s) changed

  Run 'splent feature:sync-template' to apply changes.
```

Add `--verbose` to see the diff of each changed file.

---

## Files checked

| Feature | Files |
|---------|-------|
| Without `frontend/` | `.gitignore` and `MANIFEST.in` at the root, and `src/<namespace>/<name>/assets/js/webpack.config.js` |
| With `frontend/` | `.gitignore` and `MANIFEST.in` at the root, and `frontend/.npmrc` |
| Both | [The CI file](/cli/feature/sync-template#ci) of the host the feature lives on |

Nothing else is read. A file the feature does not have shows as up to date, except the CI file, which shows as `missing`.

---

## Reference

| Argument or option | Description |
|--------------------|-------------|
| `FEATURE_IDENTIFIER` | `notes` or `splent_feature_notes`, optionally with a namespace (`splent-io/notes`) and `@<version>` |
| `--verbose`, `-v` | Show the full diff of every changed file |

It needs a selected product (`SPLENT_APP`). It reads the first copy it finds, in this order, and prints its path.

1. The working copy at the workspace root.
2. An unversioned copy in `.splent_cache`.
3. A snapshot, the one you name with `@<version>`, else the one the product pins, else the highest.

| Message | Meaning |
|---------|---------|
| `(generated with unknown CLI version)` | The feature's `pyproject.toml` records no CLI version |
| `Feature '<id>' not found at the workspace root or in .splent_cache.` | No copy to read. Exits 1 |

---

## See also

- [`feature:contract`](/cli/feature/contract) manages the feature's `pyproject.toml`.
- [`feature:create`](/cli/feature/create) writes these files in a new feature.
