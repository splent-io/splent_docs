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

Turns a pinned feature into an editable one at the workspace root, a git working copy on `main` that the running product uses at once. Run it when you need to change a feature the product pins.

---

## Example

```bash
splent feature:unlock splent_feature_notes
splent feature:unlock --all
```

```
  notes (v1.2.7) -> editable
    copying to workspace root...
    reinstalling in web container...
    compiling assets...
    ready.
```

The product's link moves from the snapshot to the working copy.

| | Link | Points at |
|---|------|-----------|
| Pinned | `features/splent_io/splent_feature_notes@v1.2.7` | `.splent_cache/features/splent_io/splent_feature_notes@v1.2.7` |
| Editable | `features/splent_io/splent_feature_notes` | `../../../splent_feature_notes`, the workspace root |

## Options

| Argument / Option | Description |
|-------------------|-------------|
| `<feature_name>` | The feature, `splent_feature_notes` or `splent-io/splent_feature_notes`, looked up in `features`, `features_dev` and `features_prod`. |
| `--all` | Every pinned feature of the product. When at least one is converted, it also runs [`product:resolve`](/cli/product/resolve) and [`product:restart`](/cli/product/restart). |
| `--force` | Accepted, with no effect. Unlock runs whatever the feature's lifecycle state. |

---

## What it does

1. **Copies the snapshot** from `.splent_cache/` to the workspace root (`/workspace/<feature_name>/`) and makes its files writable again.
2. **Sets up git.** It points `origin` at the configured forge (SSH when a key reaches it, `ssh://git@git.splent.io:2223/...` by default, otherwise HTTPS), restores the normal fetch refspec, fetches the full history of a shallow copy, switches to `main` and pulls. A checkout cloned from another forge is repointed too.
3. **Removes the `@version`** from the entry in `pyproject.toml`.
4. **Replaces the link**, from the cache to the workspace root.
5. **Runs `pip install -e`** in the web container, so the running app picks up the new path with no restart.
6. **Compiles the webpack assets** in the web container, when the feature has a `webpack.config.js`.
7. **Checks that you can push**, through the forge API when a token is set, and suggests [`feature:fork`](/cli/feature/fork) when you cannot.

Only the entries this command changes are edited in the product's `pyproject.toml`. Comments, blank lines, key order and quote style stay as they were. The edited file is parsed again and compared with what was intended. When the edit cannot be made exactly, the command writes nothing, prints `<path> was left as it was, because <reason>` and exits 1, and the copy it made at the workspace root is removed again.

---

## Special cases

- **A feature already editable** is reported as `already editable` and skipped.
- **A failed conversion** (no cached snapshot, a failed copy, a failed git step) exits 1. A copy this run made is removed, so a feature is never left half converted. With `--all`, the features that did convert are still resolved and restarted first.
- **A working copy that is not a repository of its own**, or that sits inside another one, is refused with `<path> is not a git repository of its own, so its remote and branch were left alone. Move it aside and run the command again.`
- **A fork.** When `origin` pointed at another namespace, the command prints `origin pointed at <old> and now points at <new>. Add the old one back with 'git remote add' if you still need it.`, with both URLs free of credentials.

## Requirements

- A selected product (`SPLENT_APP`) that declares the feature.
- The feature's snapshot in `.splent_cache`.

## See also

- [`feature:release`](/cli/feature/release). Publish the changes and pin a release again
- [`feature:attach`](/cli/feature/attach). Pin a specific release
- [SPLENT Cache](/cache). How pinned and editable features work
