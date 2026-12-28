---
layout: default
title: feature:hook-remove
parent: Feature Contracts & Hooks
grand_parent: SPLENT CLI
permalink: /cli/feature/hook-remove
nav_order: 4
---

# feature:hook-remove
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`feature:hook-remove` removes a template hook from an editable feature. It deletes the `register_template_hook` call from `hooks.py` and the slot from the feature's contract.

```bash
splent feature:hook-remove splent_feature_notes layout.sidebar
```

```
Remove hook registration for slot 'layout.sidebar' from splent_feature_notes? [y/N]: y
✅ Hook registration 'layout.sidebar' removed from hooks.py.
✅ Contract updated in pyproject.toml.
```

The callback function stays. To remove it too, with its decorators, add `--with-function`.

```bash
splent feature:hook-remove splent_feature_notes layout.sidebar --with-function -y
```

If `hooks.py` still uses the function, for example for another slot, it is kept.

```
⚠  Function 'render_notes_sidebar()' kept: it is still used elsewhere in hooks.py.
```

---

## Reference

It needs a selected product (`SPLENT_APP`), and the feature at the workspace root or in `.splent_cache/features/<namespace>/<feature_name>/`.

| Argument or option | Description |
|--------------------|-------------|
| `FEATURE_REF` | An editable feature, `splent_feature_notes` or `splent-io/splent_feature_notes` |
| `SLOT` | The hook slot to remove |
| `--with-function` | Also remove the callback's definition |
| `-y`, `--yes` | Skip the confirmation prompt |

In `pyproject.toml` only `[tool.splent.contract.provides].hooks` changes. `[tool.splent.contract.extensible].hooks` stays as it was.

| Message | What to do |
|---------|------------|
| `Hook slot '<slot>' not found in hooks.py.` | Run `feature:hooks` to see the registered slots |
| `Editable feature not found: <name>` | Create the feature, or run `feature:unlock` on a pinned one |
| `feature:hook-remove only works on editable features.` | Drop the `@version` suffix |

---

## See also

- [`feature:hooks`](/cli/feature/hooks) lists the current hooks.
- [`feature:hook-add`](/cli/feature/hook-add) adds a hook.
- [Template system](/framework/template-system) explains how hooks work at runtime.
