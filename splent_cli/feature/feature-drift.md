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

Shows which of the scaffold files SPLENT owns in a feature differ from what the current CLI's templates would write. It only reads. Apply the changes with [`feature:sync-template`](/cli/feature/sync-template).

---

## Example

```bash
splent feature:drift notes
```

```
  Drift report for splent_io/splent_feature_notes  (generated with CLI v1.0.0, current CLI v1.2.1)
  ────────────────────────────────────────────────────────────────────────
  /workspace/splent_feature_notes

  scaffold files  [SPLENT-owned — safe to update]
    .gitignore                                         ✔  up to date
    MANIFEST.in                                        ✔  up to date
    webpack.config.js                                  ⚠  3 line(s) changed

  Run 'splent feature:sync-template' to apply changes.
```

## Options

| Argument or option | Description |
|-------------------|-------------|
| `<feature_name>` | The feature, by its short name (`notes`) or its package name (`splent_feature_notes`), either one under a namespace (`splent-io/notes`), optionally with `@<version>`. |
| `--verbose`, `-v` | Show the full unified diff of every changed file. |

---

## Files checked

| File | Location |
|------|----------|
| `.gitignore` | Feature root |
| `MANIFEST.in` | Feature root |
| `webpack.config.js` | `src/<namespace>/<name>/assets/js/` |

Your code, `templates/`, `assets/js/scripts.js` and `pyproject.toml`, which [`feature:contract`](/cli/feature/contract) manages, are never inspected.

## Which copy it reads

The editable copy at the workspace root first, then an unversioned copy in `.splent_cache`. Otherwise a versioned snapshot, the one named with `<feature>@<version>`, else the version the selected product pins, else the highest version (`v1.10.0` beats `v1.9.0`). The report prints the directory it read under the header.

## Special cases

- **No CLI version recorded** in the feature's `pyproject.toml`. The header says `(generated with unknown CLI version)`.
- **No copy found.** It stops with `Feature '<id>' not found at the workspace root or in .splent_cache.`

## Requirements

- A selected product (`SPLENT_APP`).
