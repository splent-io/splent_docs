---
layout: default
title: feature:git
parent: Feature Development
grand_parent: SPLENT CLI
permalink: /cli/feature/git
nav_order: 2
---

# feature:git
{: .no_toc }

Runs any git command inside a feature's directory, wherever it lives on disk. It prints the directory before git's output, and exits with git's exit code, so it works in scripts and CI steps.

---

## Example

```bash
splent feature:git notes status
```

```
  📁 /workspace/splent_feature_notes
On branch main
Changes not staged for commit:
  modified:   src/splent_io/splent_feature_notes/tests/unit/test_notes_service.py
```

Any git subcommand works, and its arguments pass through untouched.

```bash
splent feature:git notes commit -m "fix test patch path"
splent feature:git notes push
splent feature:git notes log --oneline -5
splent feature:git notes checkout -b fix/my-fix
```

## Options

| Argument | Description |
|----------|-------------|
| `<feature_name>` | The feature, short (`notes`) or full (`splent_feature_notes`). |
| `<git_args>` | The git subcommand and its arguments. |

---

## Which directory

1. The feature's symlink in `<product>/features/<namespace>/`, resolved to its target, the workspace root for an editable feature and the cache entry for a pinned one.
2. Otherwise `.splent_cache/features/<namespace>/<name>[@version]/`.
3. Otherwise `<workspace>/<name>/`.

A pinned snapshot is a shallow, read-only clone of a tag, so commit in the editable copy (see [`feature:unlock`](/cli/feature/unlock)).

## Requirements

- A selected product (`SPLENT_APP`).

## See also

- [`feature:pull`](/cli/feature/pull). Pull every editable feature at once
- [`feature:upgrade`](/cli/feature/upgrade). Move a feature to a newer version
