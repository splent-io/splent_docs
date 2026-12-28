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

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`feature:pull` updates your editable features, the working copies at the workspace root. It fetches each one and fast-forwards those that are behind their upstream.

```bash
splent feature:pull
```

```
Pulling 3 editable feature(s):

  updated  splent_feature_reports                   a1b2c3d → e4f5a6b  (2 commit(s))
  skipped  splent_feature_tags                      uncommitted changes; 1 upstream commit(s) waiting

1 updated, 1 current, 1 skipped, 0 failed.
```

To pull only one, name it.

```bash
splent feature:pull splent_io/splent_feature_notes
```

To update the framework, the CLI, products and product lines too, or to clone the features you lack, use [`workspace:sync`](/cli/workspace/sync).

---

## What is left alone
{: #skipped }

Nothing is merged, rebased, reset or stashed.

| It says | Why | What to do |
|---------|-----|------------|
| `skipped` | Uncommitted changes to tracked files, commits on both sides, no branch checked out, or a branch with no upstream | Sort it out with [`feature:git`](/cli/feature/git), then pull again |
| `ahead` | It has unpushed commits and nothing to pull | Push when you want |
| `gone` | The forge no longer has the repository | Move the folder out of the workspace root to keep its history, or delete it. See [A repository the forge no longer has](/cli/workspace/sync#gone) |

---

## Reference

| Argument or option | Description |
|--------------------|-------------|
| `FEATURE_REF` | Optional. Pull only this feature. The namespace and the `splent_feature_` prefix are optional. Without a namespace, every editable copy with that name is pulled |
| `--dry-run` | Fetch and report what is behind, without fast-forwarding |
| `--jobs N`, `-j N` | Features handled at once, 8 by default |
| `--verbose`, `-v` | List the features that were already up to date too |

It needs no selected product. It exits 1 when a fetch or a fast-forward failed. Skipped and gone features do not count as failures.

---

## See also

- [`feature:status`](/cli/feature/status) shows which features are editable.
