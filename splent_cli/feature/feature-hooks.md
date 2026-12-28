---
layout: default
title: feature:hooks
parent: Feature Contracts & Hooks
grand_parent: SPLENT CLI
permalink: /cli/feature/hooks
nav_order: 2
---

# feature:hooks
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`feature:hooks` lists the template hooks a feature registers in its `hooks.py`.

```bash
splent feature:hooks splent_feature_notes
```

```
  Template hooks · splent_feature_notes
  ────────────────────────────────────────────────────────────
  Slot                                       Function
  ────────────────────────────────────────────────────────────
  layout.authenticated_sidebar               notes_sidebar

  Manage hooks with:  splent feature:hook-add splent_feature_notes <slot> <function>
```

---

## Reference

| Argument or option | Description |
|--------------------|-------------|
| `splent_feature_notes` | The editable copy at the workspace root, then an unversioned copy in the cache. Also `splent-io/splent_feature_notes` |
| `splent_feature_notes@v1.2.7` | That release, in `.splent_cache/features/<namespace>/` |
| `--json` | Print an array of `{"slot": ..., "function": ...}` objects |

| Message | When |
|---------|------|
| `hooks.py not found.` | The feature has no `hooks.py` |
| `No hooks registered.` | `hooks.py` registers nothing |
| `Feature not found at workspace root or cache: <name>` | No copy of the feature was found |

It needs a selected product (`SPLENT_APP`).

---

## See also

- [`feature:hook-add`](/cli/feature/hook-add) and [`feature:hook-remove`](/cli/feature/hook-remove) add and remove a hook.
- [Template system](/framework/template-system) explains how hooks work at runtime.
