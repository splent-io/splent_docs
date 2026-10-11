---
layout: default
title: feature:delete
parent: Feature Lifecycle
grand_parent: SPLENT CLI
permalink: /cli/feature/delete
nav_order: 9
---

# feature:delete
{: .no_toc }

Deletes a versioned snapshot, `<feature>@<version>`, from the local cache. It changes no product, but it warns you about every product in the workspace that pins that version, since they break until they detach it or move to another version.

---

## Example

```bash
splent feature:delete splent_io/splent_feature_notepad v1.2.7
```

Without a namespace, `splent-io` is used.

## Options

| Option | Description |
|--------|-------------|
| `--force` | Delete without asking, even when a product uses the version. |

---

## What it does

1. Checks the namespace, name and version. The name is the full package name, so a short name such as `notepad` is refused with `Invalid feature name 'notepad'`. A version holds only letters, digits, `.`, `-` and `_`, never `..`.
2. Finds the folder `.splent_cache/features/<namespace>/<feature_name>@<version>`, and stops when it is not there. Only a real folder directly inside that namespace is deleted, and a symlinked entry is refused with `Refusing to delete <path>: it is not a cached feature folder inside <dir>.`
3. Lists every product in the workspace whose `pyproject.toml` names that version, and asks for confirmation when there is one, unless `--force` is given.
4. Deletes the folder.
