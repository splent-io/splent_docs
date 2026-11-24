---
layout: default
title: feature:pull
parent: Feature Development
grand_parent: SPLENT CLI
permalink: /cli/feature/pull
nav_order: 1
---

# feature:pull
{: .no_toc }

## Introduction

`feature:pull` fetches your editable features, the working copies at the workspace root, and fast-forwards each one that is behind its upstream. Use it to bring every feature you develop up to date in one go. Pinned snapshots in `.splent_cache` are never touched.

```bash
splent feature:pull
```

```
Pulling 3 editable feature(s):

  updated  splent_feature_reports                   a1b2c3d → e4f5a6b  (2 commit(s))
  skipped  splent_feature_tags                      uncommitted changes; 1 upstream commit(s) waiting

1 updated, 1 current, 1 skipped, 0 failed.
```

It is the features-only part of [`workspace:sync`](/cli/workspace/sync), and both decide in the same way what is safe to update. To update the framework, the CLI, products and product lines too, or to clone the features the workspace lacks, use `workspace:sync`.

---

## Pulling one feature

```bash
splent feature:pull splent_io/splent_feature_notes
```

The namespace and the `splent_feature_` prefix are optional, so `notes` works too. Without a namespace, every editable copy with that name is pulled.

---

## What is left alone
{: #skipped }

Nothing is merged, rebased, reset or stashed. A feature is left exactly as it was, and reported as `skipped`, when it has uncommitted changes to tracked files, when it has commits of its own and the upstream has others, when it is not on a branch, or when its branch has no upstream. One with unpushed commits and nothing to pull is shown as `ahead`.

Sort a skipped feature out with [`feature:git`](/cli/feature/git), then pull again.

A feature whose repository the forge no longer has is shown as `gone`, and the command ends with what to do with its folder: move it out of the workspace root to keep its history, or delete it. See [A repository the forge no longer has](/cli/workspace/sync#gone).

---

## Reference

| Argument or option | Description |
|--------------------|-------------|
| `FEATURE_REF` | Optional. Pull only this feature. Without it, every editable feature at the workspace root is pulled |
| `--dry-run` | Fetches and reports what is behind, without fast-forwarding |
| `--jobs N`, `-j N` | Features handled at once, 8 by default |
| `--verbose`, `-v` | Lists the features that were already up to date too |

It needs no selected product. The command exits with 1 when a fetch or a fast-forward failed. A skipped or gone feature is not a failure.

---

## See also

- [`workspace:sync`](/cli/workspace/sync) updates the whole workspace and clones what the marketplace offers.
- [`feature:git`](/cli/feature/git) runs any other git command in a feature.
- [`feature:status`](/cli/feature/status) shows which features are editable.
