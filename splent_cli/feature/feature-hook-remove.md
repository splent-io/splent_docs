---
layout: default
title: feature:hook:remove
parent: Feature Contracts & Hooks
grand_parent: SPLENT CLI
permalink: /cli/feature/hook-remove
nav_order: 4
---

# feature:hook:remove
{: .no_toc }

Removes a template hook from an editable feature. It deletes the `register_template_hook` call from `hooks.py` and the slot from the feature's contract, and keeps the callback unless you ask for it to go too.

---

## Example

Remove the registration and keep the function, to reuse it for another slot.

```bash
splent feature:hook:remove splent_feature_notes layout.sidebar
```

Remove the function too, without the confirmation prompt.

```bash
splent feature:hook:remove splent_feature_notes layout.sidebar --with-function -y
```

## Options

| Argument or option | Description |
|--------------------|-------------|
| `<feature_ref>` | An editable feature, `splent_feature_notes` or `splent-io/splent_feature_notes` |
| `<slot>` | The hook slot to remove, such as `layout.sidebar` |
| `--with-function` | Also remove the callback's definition, with its decorators. |
| `-y`, `--yes` | Skip the confirmation prompt. |

---

## What it does

1. Removes the `register_template_hook("<slot>", func)` line from `hooks.py`.
2. With `--with-function`, removes the function too, unless `hooks.py` still refers to it (for instance another slot with the same callback). Then it keeps it and warns `Function '<name>()' kept: it is still used elsewhere in hooks.py.`
3. Removes the slot from `[tool.splent.contract.provides].hooks`. `[tool.splent.contract.extensible].hooks`, comments and multi-line arrays are left intact.

## Requirements

- A selected product (`SPLENT_APP`).
- An editable feature, without an `@version` suffix, at the workspace root or in `.splent_cache/features/<namespace>/<feature_name>/`. Otherwise the command stops with `Editable feature not found: <name>`, as [`feature:hook:add`](/cli/feature/hook-add) does.
- The slot registered in `hooks.py`.

## See also

- [`feature:hooks`](/cli/feature/hooks). List the current hooks
- [`feature:hook:add`](/cli/feature/hook-add). Add a hook
- [Template system](/framework/template-system). How hooks work at runtime
