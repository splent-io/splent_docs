---
layout: default
title: feature:rename
parent: Feature Development
grand_parent: SPLENT CLI
permalink: /cli/feature/rename
nav_order: 3
---

# feature:rename
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`feature:rename` renames a feature you have not published yet, the one at the workspace root, and updates every product that uses it.

```bash
splent feature:rename splent_feature_notepad splent_feature_notes
```

```
  Renamed splent_feature_notepad to splent_feature_notes
  21 files rewritten, 2 files or folders renamed
  my_first_app: pyproject.toml
  my_first_app: features/splent_io/splent_feature_notes
  Run splent product:derive so the running product picks up the new name.
```

A feature with a git remote or a tag counts as published and is refused. Create it again under the new name with [`feature:create`](/cli/feature/create).

---

## What it renames

- The folder at the workspace root, and every file or folder inside that carries the name, such as `src/<namespace>/splent_feature_notepad/` and `templates/notepad/`.
- The entry in `features`, `features_dev` and `features_prod` of every product in the workspace, and its link in `features/<namespace>/`. Comments, blank lines, key order and quote style stay as they were.
- Every spelling of the name inside the files.

| Spelling | Example |
|----------|---------|
| Full name | `splent_feature_notepad`, `splent-feature-notepad` |
| Short name | `notepad_bp`, `/notepad`, `templates/notepad/` |
| Class names | `NotepadService`, `SplentFeatureNotepadBehavior` |
| Upper case | `NOTEPAD_PATH`, `SPLENT_FEATURE_NOTEPAD` |

A name inside a longer word stays, so `splent_feature_notepad_admin` and `mynotepad` are not touched. Binary files, `.git`, `node_modules` and caches are skipped.

When another feature's `pyproject.toml` or a product's UVL model still names the old feature, the command lists those files so you can edit them.

{: .warning }
> A short name that is a common word renames that word too. Check `git diff` in the feature after renaming.

---

## Reference

| Argument or option | Description |
|--------------------|-------------|
| `OLD_NAME` | The feature's current name, with or without `splent_feature_` |
| `NEW_NAME` | The new name, with or without `splent_feature_` |
| `-n`, `--namespace` | The feature's namespace, when two editable features share the name |

Each of these exits 1 and changes nothing.

| Message | What to do |
|---------|------------|
| `No editable feature '<name>' at the workspace root.` | Check the name. Only a feature you are developing can be renamed |
| `'<name>' is not a valid feature name.` | Use lowercase letters, digits and underscores, starting with a letter |
| `<path> already exists.` | Pick another name |
| `A versioned feature cannot be renamed.` | Drop the `@version` |
| `'<name>' cannot be renamed, it has a git remote...` | The feature is published. Create it again under the new name |
| `Cannot rename: <path> could not be read as UTF-8 text (...).` | Fix or remove that file |
| `Rename failed (...). Nothing was changed.` | Read the reason. The feature is as it was |

The warning `Could not update <product>/pyproject.toml` means the feature was renamed but that product was not. Edit its entry by hand.
