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
  ────────────────────────────────────────────────────────────────────────
  /workspace/splent_feature_auth

  scaffold files  [SPLENT-owned — safe to update]
    .gitignore                                         ✔  up to date
    MANIFEST.in                                        ✔  up to date
    webpack.config.js                                  ⚠  3 line(s) changed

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
- Reads the editable copy at the workspace root first, then a legacy editable copy in `.splent_cache`. Otherwise it reads a versioned snapshot. That is the one named with `<feature>@<version>`, else the version the active product pins, else the highest version (`v1.10.0` beats `v1.9.0`). The report prints the directory it read under the header.
- When no copy is found, the command stops with `Feature '<id>' not found at the workspace root or in .splent_cache.`

---

## Requirements

- A product must be selected (`SPLENT_APP` set).
