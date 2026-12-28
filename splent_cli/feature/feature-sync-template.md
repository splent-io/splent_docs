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

`feature:sync-template` updates the scaffold files SPLENT owns in a feature to the current templates. Run it when [`feature:drift`](/cli/feature/drift) reports a difference, usually after a CLI upgrade.

```bash
splent feature:sync-template notes
```

```
  Files to update (1):

    MANIFEST.in  (3 line(s) changed)

  Proceed with update? [y/N]: y

  ✔  MANIFEST.in

  Done.
```

| Feature | Files SPLENT owns |
|---------|-------------------|
| With `frontend/` | `.gitignore`, `MANIFEST.in`, `frontend/.npmrc` |
| Without `frontend/` | `.gitignore`, `MANIFEST.in`, `src/<namespace>/<feature>/assets/js/webpack.config.js` |

Only a file that exists and differs is rewritten. Your sources, templates, `scripts.js` and `pyproject.toml` are never touched. For the contract, use [`feature:contract`](/cli/feature/contract).

---

## Reference

| Argument or option | Description |
|--------------------|-------------|
| `FEATURE_IDENTIFIER` | A short name (`notes`), a package name (`splent_feature_notes`), or either under a namespace (`splent-io/notes`). The editable copy at the workspace root, or an unversioned copy in `.splent_cache` |
| `--dry-run` | Show what would change and write nothing |
| `--yes` | Skip the confirmation prompt |

Each of these exits 1.

| Message | What to do |
|---------|------------|
| `<name>@<version> is a pinned snapshot in .splent_cache, which is never modified.` | Run `feature:unlock <name>`, then sync the editable copy |
| `Feature '<name>' not found at the workspace root or in .splent_cache.` | Check the name |
| `Refusing to write to <path>: it is not an editable feature copy ...` | The copy resolves elsewhere, such as a link into a snapshot. Unlock the feature |
| `Could not write <file>: <reason>` | Fix the file's permissions and run again |

It needs a selected product (`SPLENT_APP`). For products, use [`product:sync-template`](/cli/product/sync-template).
