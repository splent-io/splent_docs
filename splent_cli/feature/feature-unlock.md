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

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`feature:unlock` turns a pinned feature into an editable one, a git working copy on `main` at the workspace root. The running product uses it at once.

```bash
splent feature:unlock splent_feature_notes
```

```
  notes (v1.2.0) -> editable
    copying to workspace root...
    reinstalling in web container...
    ready.
```

To unlock every pinned feature, pass `--all`. [`product:resolve`](/cli/product/resolve) and [`product:restart`](/cli/product/restart) run at the end.

```bash
splent feature:unlock --all
```

```
  Converting 3 feature(s) to editable:
  ...
  3/3 converted.
```

---

## What changes

| Where | Change |
|-------|--------|
| `<workspace>/<feature>/` | A writable copy of the snapshot. A copy already there is kept |
| Its git repository | `origin` points at the configured forge, the full history is fetched, and `main` is checked out and pulled. If `origin` pointed at another namespace, the old URL is printed |
| The product's `features/` | The link moves from the cache to the copy |
| `pyproject.toml` | The entry loses its `@version`. Comments, blank lines, key order and quote style stay as they were |
| Its frontend | Compiled, if it has webpack assets or a `frontend/` folder |

If a conversion fails it is undone, and the copy this run made is removed.

---

## When you cannot push to it

```
    note: no push access to splent-io/splent_feature_notes
    use 'splent feature:fork' to work on your own copy
```

You see this only with a forge token set. Work on your own copy with [`feature:fork`](/cli/feature/fork).

---

## Reference

It needs a selected product (`SPLENT_APP`) that declares the feature, and the feature's snapshot in `.splent_cache`.

| Argument or option | Description |
|--------------------|-------------|
| `FEATURE_NAME` | `splent_feature_notes` or `splent-io/splent_feature_notes`. Not with `--all` |
| `--all` | Every pinned feature of the product |
| `--force` | Accepted, with no effect |

| Message | Exit | What to do |
|---------|------|------------|
| `already editable` | 0 | Nothing |
| `<feature> not found in pyproject.` | 1 | Check the name the product declares |
| `cached version not found: <path>` | 1 | Fetch it with `feature:clone` |
| `git setup failed: ...` | 1 | Read git's error. The copy this run made was removed |
| `<path> is not a git repository of its own` | 1 | Move the folder aside and run the command again |

---

## See also

- [`feature:release`](/cli/feature/release) publishes your changes and pins the release again.
- [`feature:add`](/cli/feature/add) adds an editable copy you already have.
- [SPLENT Cache](/cache) explains pinned and editable features.
