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

## Introduction

`feature:rename` renames a feature you are developing, the one at the workspace root, and updates every product that uses it. It is for a feature that has not been published yet.

```bash
splent feature:rename splent_feature_notepad splent_feature_notes
```

The `splent_feature_` prefix is optional, so `splent feature:rename notepad notes` does the same.

```
  Renamed splent_feature_notepad to splent_feature_notes
  21 files rewritten, 2 files or folders renamed
  my_first_app: pyproject.toml
  my_first_app: features/splent_io/splent_feature_notes
  Run splent product:derive so the running product picks up the new name.
```

---

## What it renames

1. The folder `/workspace/splent_feature_notepad` and every file or folder inside whose name carries the feature's name, such as `src/<namespace>/splent_feature_notepad/` and `templates/notepad/`.
2. Every spelling of the name inside the files, as the scaffold writes it.

| Spelling | Example |
|----------|---------|
| Full name | `splent_feature_notepad`, `splent-feature-notepad` |
| Short name | `notepad_bp`, `/notepad`, `templates/notepad/` |
| Class names | `NotepadService`, `SplentFeatureNotepadBehavior` |
| Upper case | `NOTEPAD_PATH`, `SPLENT_FEATURE_NOTEPAD` |

3. The entry in `features`, `features_dev` and `features_prod` of every product in the workspace, and its link in `features/<namespace>/`.

A name inside a longer word stays as it is, so `splent_feature_notepad_admin` and `mynotepad` are not touched. Binary files, `.git`, `node_modules` and caches are skipped.

Every file is read before anything changes, and a failure while applying puts everything back as it was. Only the feature entries are edited in each product's `pyproject.toml`. Comments, blank lines, key order and quote style stay as they were.

When another feature's `pyproject.toml` or a product's UVL model still names the old feature, the command lists those files at the end so you can edit them.

{: .note }
> A short name that is a common word renames that word too. Check `git diff` in the feature after renaming.

---

## Git

A feature with a local repository, as `feature:create` makes, can be renamed. One with a remote or a tag has been published, and its name already lives on a forge or in someone else's `pyproject.toml`, so the command refuses. Create the feature again under the new name instead.

---

## Reference

### Arguments and options

| Argument / Option | Description |
|-------------------|-------------|
| `OLD_NAME` | The feature's current name, with or without `splent_feature_` |
| `NEW_NAME` | The new name |
| `-n`, `--namespace` | The feature's namespace, when two editable features share the name |

### Errors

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

{: .note }
> When a product's `pyproject.toml` cannot be edited exactly, the command warns `Could not update <product>/pyproject.toml` with the reason. The feature is still renamed, so edit the entry by hand.
