---
layout: default
title: feature:unlock
parent: Feature Lifecycle
grand_parent: SPLENT CLI
permalink: /cli/feature/unlock
nav_order: 8
---

# feature:unlock
{: .no_toc }

## Introduction

`feature:unlock` turns a pinned feature into an editable one. It puts a git working copy on `main` at the workspace root, and the running product uses it at once. Run it when you need to change a feature your product pins.

```bash
splent feature:unlock splent_feature_notes
```

```
  notes (v1.2.0) -> editable
    copying to workspace root...
    reinstalling in web container...
    ready.
```

The product's link moves from the read-only snapshot to your working copy.

| | Link | Points at |
|---|------|-----------|
| Pinned | `features/splent_io/splent_feature_notes@v1.2.0` | `.splent_cache/features/splent_io/splent_feature_notes@v1.2.0` |
| Editable | `features/splent_io/splent_feature_notes` | `../../../splent_feature_notes`, at the workspace root |

Only the entry this command changes is edited in `pyproject.toml`, which loses its `@version`. Comments, blank lines, key order and quote style stay as they were.

---

## Unlocking every pinned feature

```bash
splent feature:unlock --all
```

Every pinned feature of the product is converted, one after the other. When at least one converts, it then runs [`product:resolve`](/cli/product/resolve) and [`product:restart`](/cli/product/restart).

```
  2 feature(s) already editable, skipping.
  Converting 3 feature(s) to editable:
  ...
  3/3 converted.
```

---

## What your working copy gets

The snapshot is copied to `<workspace>/<feature>/` and made writable. A copy already there is kept and used.

Then git is set up. `origin` points at the configured forge, over SSH when a key reaches it and over HTTPS otherwise. The full history is fetched, `main` is checked out and pulled.

When `origin` pointed at another namespace, you are told.

```
    origin pointed at <old url> and now points at <new url>. Add the old one back with 'git remote add' if you still need it.
```

A feature with webpack assets or a `frontend/` folder is compiled too, with the line `compiling assets...`.

---

## When you cannot push to it

```
    note: no push access to splent-io/splent_feature_notes
    use 'splent feature:fork' to work on your own copy
```

With a forge token set, the forge is asked whether you can push. When you cannot, fork the feature with [`feature:fork`](/cli/feature/fork) and work on your copy.

---

## Advanced

{: .note }
> A conversion that fails is undone. The copy this run made at the workspace root is removed, so a feature is never left half converted. With `--all`, the features that did convert are still resolved and restarted.

{: .note }
> A working copy that is not a git repository of its own, or that sits inside another one, is refused. Move it aside and run the command again.

---

## Reference

### Arguments and options

| Argument or option | Description |
|--------------------|-------------|
| `FEATURE_NAME` | `splent_feature_notes` or `splent-io/splent_feature_notes`, looked up in `features`, `features_dev` and `features_prod` |
| `--all` | Every pinned feature of the product |
| `--force` | Accepted, with no effect. Unlock runs whatever the feature's lifecycle state |

Pass a feature name or `--all`, not both.

### Messages

| Message | Exit | What to do |
|---------|------|------------|
| `already editable` | 0 | Nothing to do |
| `<feature> not found in pyproject.` | 1 | Check the name the product declares |
| `cached version not found: <path>` | 1 | Fetch it with `feature:clone` |
| `git setup failed: ...` | 1 | Read git's error. The copy was removed |
| `<path> was left as it was, because <reason>` | 1 | Make the edit by hand. The copy was removed |
| `<n>/<m> converted.` with `n < m` | 1 | Read the error above each feature that failed |

---

## Requirements

- A selected product (`SPLENT_APP`) that declares the feature.
- The feature's snapshot in `.splent_cache`.

---

## See also

- [`feature:release`](/cli/feature/release) publishes your changes and pins the release again.
- [`feature:attach`](/cli/feature/attach) pins a specific release.
- [`feature:add`](/cli/feature/add) adds an editable copy you already have.
- [SPLENT Cache](/cache) explains pinned and editable features.
