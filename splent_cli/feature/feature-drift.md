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

Show which SPLENT-owned feature scaffold files have drifted from the current templates.

---

## Usage

```
splent feature:drift <feature_name> [--verbose]
```

| Argument / Option | Description |
|-------------------|-------------|
| `<feature_name>` | Feature to inspect (`splent_feature_auth` or `splent-io/splent_feature_auth`). |
| `--verbose` / `-v` | Show the full unified diff for every changed file. |

---

## Examples

```
splent feature:drift splent_feature_auth
splent feature:drift splent_feature_auth --verbose
```

### Example output

```
  Drift report for splent_io/splent_feature_auth   (generated with CLI v1.0.0, current CLI v1.2.1)
  ────────────────────────────────────────────────────────────────────────────

  scaffold files  [SPLENT-owned — safe to update]
    webpack.config.js                                  ⚠  3 line(s) changed
    MANIFEST.in                                        ✔  up to date
    .gitignore                                         ✔  up to date

  Run 'splent feature:sync-template' to apply changes.
```

---

## Description

Re-renders the current scaffold templates and compares them against what is on disk. Only the three scaffold files that SPLENT fully owns are checked. All developer source code is ignored.

**Files checked**.

| File | Location |
|------|----------|
| `.gitignore` | Feature root |
| `MANIFEST.in` | Feature root |
| `webpack.config.js` | `src/{org}/{name}/assets/js/` |

**Never inspected** (developer-owned).
- `routes.py`, `models.py`, `services.py`, `repositories.py`, `forms.py`, `seeders.py`
- `templates/`, `assets/js/scripts.js`
- `pyproject.toml` (managed by `feature:contract`)

---

## Notes

- Features generated before `cli_version` tracking show `(generated with unknown CLI version)`.
- This command is read-only. To apply changes, use `feature:sync-template`.
- Looks only in `.splent_cache/features/<namespace>/`, at a legacy editable copy there first, otherwise at a versioned snapshot. An editable feature at the workspace root is not inspected; if the feature also has a snapshot in the cache, that snapshot is what gets reported.

---

## Requirements

- A product must be selected (`SPLENT_APP` set).
