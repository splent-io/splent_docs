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

Brings a feature's SPLENT-owned scaffold files up to date with the current templates, without touching your code. It renders the templates again and overwrites only the files that differ.

---

## Example

```bash
splent feature:sync-template splent_feature_notes --dry-run
splent feature:sync-template splent_feature_notes
```

```
  Files to update (1):

    src/splent_io/splent_feature_notes/assets/js/webpack.config.js (3 line(s) changed)

  Proceed with update? [y/N]: y

  ✔  src/splent_io/splent_feature_notes/assets/js/webpack.config.js

  Done.
```

## Options

| Argument / Option | Description |
|-------------------|-------------|
| `<feature_name>` | The feature, by its short name (`notes`) or its package name (`splent_feature_notes`), either one under a namespace (`splent-io/notes`). |
| `--dry-run` | Show what would change and write nothing. |
| `--yes` | Skip the confirmation prompt. |

---

## What it does

| Updated | Never touched |
|---------|---------------|
| `.gitignore` and `MANIFEST.in` at the feature root | `routes.py`, `models.py`, `services.py`, `repositories.py`, `forms.py`, `seeders.py` |
| `src/{org}/{name}/assets/js/webpack.config.js` | `templates/` and `assets/js/scripts.js` |
| | `pyproject.toml`. Use [`feature:contract`](/cli/feature/contract) for the contract |

It updates the editable copy at the workspace root (`<workspace>/<feature_name>/`), or an unversioned copy in `.splent_cache`. A pinned snapshot is never modified.

---

## Special cases

All of these exit 1.

- **A pinned snapshot.** `<feature_name>@<version> is a pinned snapshot in .splent_cache, which is never modified.`, then `Run 'splent feature:unlock <feature_name>' to get an editable copy at the workspace root, then sync that copy.`
- **A name with `..` or an extra `/`.** Reported as not found, `Feature '<feature_name>' not found at the workspace root or in .splent_cache.`
- **A copy that resolves elsewhere**, such as a root copy that links into a snapshot. `Refusing to write to <path>: it is not an editable feature copy at the workspace root or in .splent_cache.`
- **A file that cannot be written.** `Could not write <file>: <reason>`.

## Requirements

- A selected product (`SPLENT_APP`).

## See also

- [`feature:drift`](/cli/feature/drift). See what drifted before syncing
- [`product:sync-template`](/cli/product/sync-template). The same for products
