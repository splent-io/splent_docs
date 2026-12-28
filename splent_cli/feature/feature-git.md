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

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`feature:git` runs any git command inside a feature's folder.

```bash
splent feature:git notes status
```

```
  📁 /workspace/splent_feature_notes
On branch main
Changes not staged for commit:
  modified:   src/splent_io/splent_feature_notes/services.py
```

Everything after the feature name goes to git as you wrote it.

```bash
splent feature:git notes commit -m "Fix the empty state"
splent feature:git notes push
splent feature:git notes log --oneline -5
```

---

## Which folder it uses

It takes the first one it finds.

1. The feature's link in your product's `features/`. It leads to the workspace root for an editable feature, and to the cache for a pinned one.
2. `.splent_cache/features/`.
3. `<workspace>/<feature>/`.

{: .note }
> A pinned snapshot is a shallow clone of a tag. To commit, make the feature editable with [`feature:unlock`](/cli/feature/unlock).

---

## Reference

| Argument | Description |
|----------|-------------|
| `FEATURE_REF` | The feature, short (`notes`) or full (`splent_feature_notes`) |
| `GIT_ARGS` | The git subcommand and its arguments |

It needs a selected product (`SPLENT_APP`), and exits with git's exit code.

| Message | What to do |
|---------|------------|
| `No git command provided.` | Add a git subcommand after the feature name |
| `Feature '<name>' not found in cache or workspace.` | Check the name with [`feature:list`](/cli/feature/list) |

---

## See also

- [`feature:pull`](/cli/feature/pull) pulls every editable feature at once.
