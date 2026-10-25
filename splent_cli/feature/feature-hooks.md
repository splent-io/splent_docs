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

Lists the template hooks a feature registers, read from the `register_template_hook(slot, func)` calls in its `src/<namespace>/<feature_name>/hooks.py`.

---

## Example

```bash
splent feature:hooks splent_feature_notes
```

```
  Template hooks — splent_feature_notes
  ────────────────────────────────────────────────────────────
  Slot                                       Function
  ────────────────────────────────────────────────────────────
  layout.scripts                             notes_scripts
  layout.sidebar.authenticated.items         notes_sidebar_item
```

The feature can also be `splent-io/splent_feature_notes`, or `splent_feature_notes@v1.2.7` to read that snapshot in `.splent_cache/features/<namespace>/`. Without a version it reads the editable copy at the workspace root, then an unversioned copy in the cache.

## Options

| Option | Description |
|--------|-------------|
| `--json` | Print a JSON array of `{slot, function}` objects. |

## Requirements

- A selected product (`SPLENT_APP`).

## See also

- [`feature:hook:add`](/cli/feature/hook-add). Add a hook registration
- [`feature:hook:remove`](/cli/feature/hook-remove). Remove a hook registration
- [Template system](/framework/template-system). How hooks work at runtime
