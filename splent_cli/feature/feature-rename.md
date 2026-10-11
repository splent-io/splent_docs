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

Renames a local feature in `.splent_cache`, its source package and the references inside its files. When the active product uses the feature, its link and its `pyproject.toml` entry follow.

---

## Example

```bash
splent feature:rename notepad notes
splent feature:rename notepad notes --namespace splent-io
```

## Options

| Option | Description |
|--------|-------------|
| `--namespace` | The feature's namespace. Defaults to `SPLENT_FORGE_USER` (`GITHUB_USER` is read as a fallback), otherwise `splent-io`. |

---

## What it does

1. **Renames the folder** `.splent_cache/features/<namespace>/<old_name>/`, and `src/<namespace>/<old_name>/` inside it.
2. **Rewrites the references** in its `.py`, `.html`, `.toml` and `.js` files.
3. **Updates the product**, when the feature is active in it, meaning the link in `<product>/features/<namespace>/` and the entry in `pyproject.toml`.

Every file is read before anything changes. A file that is not UTF-8 text stops the rename with `Cannot rename: <path> could not be read as UTF-8 text (...). Nothing was changed.` A failure while applying puts the folder, the package and every rewritten file back as they were.

Only the feature entry is edited in the product's `pyproject.toml`. Comments, blank lines, key order and quote style stay as they were. The edited file is parsed again and compared with what was intended. When the edit cannot be made exactly, the file is left as it was and the command warns `Could not update pyproject.toml` with the reason, while the feature itself is still renamed.

---

## Special cases

- **An editable feature at the workspace root**, where `feature:create` puts it, is reported as not found. The command looks only in `.splent_cache/features/<namespace>/`.
- **A versioned name** (with `@`) cannot be renamed.
- **A feature with a `.git` directory** cannot be renamed, since it is linked to a remote.
- **A product `pyproject.toml` that is missing or unreadable.** The feature is renamed and the product is left untouched.

## Requirements

- A selected product (`SPLENT_APP`).
- The feature in `.splent_cache` under the selected namespace.
