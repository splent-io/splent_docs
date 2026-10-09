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

Rename a local feature in the cache. If the feature is active in the current product, SPLENT also updates the product reference.

---

## Usage

```
splent feature:rename <old_name> <new_name> [--namespace <namespace>]
```

### Example

```
splent feature:rename notepad notes
```

With explicit namespace.

```
splent feature:rename notepad notes --namespace splent-io
```

---

## Description

This command does the following.

- Renames a local (non-versioned) feature folder in `.splent_cache`.
- Renames the internal `src/<namespace>/<feature>/` path when present.
- Updates references inside source/templates/assets files (`.py`, `.html`, `.toml`, `.js`).
- If the feature is active in the current product, updates the following.
  - the symlink in `<product>/features/<namespace>/`
  - the feature entry inside the product `pyproject.toml`

Every file to rewrite is read before anything changes. If one of them (a `.py`, `.html`, `.toml` or `.js` file) is not UTF-8 text, the rename stops with `Cannot rename: <path> could not be read as UTF-8 text (...). Nothing was changed.` A failure while applying is rolled back completely. The folder, `src/<namespace>/<old_name>/` and every rewritten file go back to how they were.

Only the feature entry is edited in the product's `pyproject.toml`. Comments, blank lines, key order and quote style stay as they were. The edited file is parsed again and compared with what was intended. When the edit cannot be made exactly, the file is left as it was and the command warns `Could not update pyproject.toml` with the reason, while the feature itself is still renamed.

The namespace defaults to `SPLENT_FORGE_USER` if set (`GITHUB_USER` is read as a fallback), otherwise `splent-io`.

{: .warning }
The command only looks for the feature at `.splent_cache/features/<namespace>/<old_name>/`, the pre-workspace-root location. Editable features created by `feature:create` live at the workspace root (`<workspace>/<feature_name>/`) and are reported as not found.

---

## Restrictions

This command only works for local features.

- Versioned names (containing `@`) cannot be renamed.
- Features that contain a `.git` directory cannot be renamed (treated as remote-linked).

---

## Requirements

- A product must be selected (`SPLENT_APP` set).
- The feature must exist in `.splent_cache` under the selected namespace.
- Updating the product's symlink and feature entry requires a readable `pyproject.toml` in the product. If it is missing or cannot be read, the feature is renamed anyway and the product references are left untouched. 
