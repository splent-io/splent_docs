---
layout: default
title: feature:sync-template
parent: Feature Development
grand_parent: SPLENT CLI
permalink: /cli/feature/sync-template
nav_order: 8
---

# feature:sync-template
{: .no_toc }

Apply template updates to SPLENT-owned feature scaffold files without touching developer code.

---

## Usage

```
splent feature:sync-template <feature_name> [--dry-run] [--yes]
```

| Argument / Option | Description |
|-------------------|-------------|
| `<feature_name>` | Feature to update (`splent_feature_auth` or `splent-io/splent_feature_auth`). |
| `--dry-run` | Show what would change without writing any files. |
| `--yes` | Skip the confirmation prompt. |

---

## Examples

Update scaffold files (with confirmation).

```
splent feature:sync-template splent_feature_auth
```

Preview changes without applying.

```
splent feature:sync-template splent_feature_auth --dry-run
```

Non-interactive.

```
splent feature:sync-template splent_feature_auth --yes
```

### Example output

```
  Files to update (1):

    src/splent_io/splent_feature_auth/assets/js/webpack.config.js  (3 line(s) changed)

  Proceed with update? [y/N]: y

  ✔  src/splent_io/splent_feature_auth/assets/js/webpack.config.js

  Done.
```

---

## Description

Re-renders the current scaffold templates and overwrites only the files that have changed.

**Files that can be updated**.

| File | Location |
|------|----------|
| `.gitignore` | Feature root |
| `MANIFEST.in` | Feature root |
| `webpack.config.js` | `src/{org}/{name}/assets/js/` |

**Never touched**.
- `routes.py`, `models.py`, `services.py`, `repositories.py`, `forms.py`, `seeders.py`
- `templates/`, `assets/js/scripts.js`
- `pyproject.toml`. Use `feature:contract` to update the contract sections

{: .warning }
Like [`feature:drift`](/cli/feature/drift), the command looks only in `.splent_cache/features/<namespace>/`, at a legacy editable copy there first, otherwise at a versioned snapshot. An editable feature at the workspace root is not updated.

---

## Requirements

- A product must be selected (`SPLENT_APP` set).

---

## Pairs well with

- `feature:drift`. Inspect what has drifted before syncing.
- `product:sync-template`. Same workflow for products.
