---
layout: default
title: feature:discard
parent: Feature Lifecycle
grand_parent: SPLENT CLI
permalink: /cli/feature/discard
nav_order: 10
---

# feature:discard
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`feature:discard` deletes the editable copy of a feature, `<workspace>/<feature>/`. The pinned snapshots in `.splent_cache` stay.

{: .warning }
> Commits you have not pushed are lost with the copy. Check with `splent feature:git notes status` first.

```bash
splent feature:discard notes
```

```
🧩 Editable feature detected at:
   /workspace/splent_feature_notes
🗑️ Removing editable feature folder...
✅ Editable feature removed.
🎯 All versioned snapshots preserved.
```

---

## When a product still uses it

```
⚠️ This editable feature is currently being used in:
   - my_first_app
Do you want to continue and break these products? [y/N]:
```

Those products run this copy. Answer no, then pin a release in them with [`feature:attach`](/cli/feature/attach) or take the feature out with [`feature:remove`](/cli/feature/remove).

---

## Reference

| Argument or option | Description |
|--------------------|-------------|
| `FEATURE_NAME` | The feature, with or without the `splent_feature_` prefix |
| `--namespace` | Its namespace. Defaults to `SPLENT_DEFAULT_NAMESPACE`, then `splent_io` |

It needs a selected product (`SPLENT_APP`). Answering no exits 1 and removes nothing.

---

## See also

- [Editable and pinned features](/foundations/editable-and-pinned) explains where each kind lives.
- [`cache:clear`](/cli/cache/clear) removes a pinned snapshot from the cache.
