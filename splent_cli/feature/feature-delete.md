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

Delete a versioned feature snapshot from the SPLENT cache.

---

## Usage

```
splent feature:delete <namespace>/<feature_name> <version> [--force]
```

### Example

```
splent feature:delete splent_io/splent_feature_notepad v1.2.7
```

Delete without confirmation.

```
splent feature:delete splent_io/splent_feature_notepad v1.2.7 --force
```

If no namespace is provided, `splent-io` is used by default.

---

## Description

This command does the following.

- Deletes the cached folder for `feature@version` under `.splent_cache`.
- Scans all products in the workspace and warns if any product references that version.
- Asks for confirmation when the version is in use (unless `--force` is provided).

It only affects the local cache. It does not modify products automatically.

---

## Requirements

- The versioned snapshot must exist in `.splent_cache`.
- The feature name is the full package name, `splent_feature_<name>`. A short name such as `notepad` is refused with `Invalid feature name 'notepad'`.
- The namespace, name and version are validated first (a version holds only letters, digits, `.`, `-` and `_`, never `..`), and only a real folder directly inside `.splent_cache/features/<namespace>` named `<feature_name>@<version>` is deleted. A symlinked entry is refused with `Refusing to delete <path>: it is not a cached feature folder inside <dir>.`
- Use `--force` only if you know the affected products will be updated or detached.