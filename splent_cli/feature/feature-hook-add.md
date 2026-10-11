---
layout: default
title: feature:hook:add
parent: Feature Contracts & Hooks
grand_parent: SPLENT CLI
permalink: /cli/feature/hook-add
nav_order: 3
---

# feature:hook:add
{: .no_toc }

Adds a template hook to an editable feature. It writes a callback stub and its `register_template_hook` call into `hooks.py`, and lists the slot in the feature's contract.

---

## Example

```bash
splent feature:hook:add splent_feature_notes layout.sidebar render_notes_sidebar
```

The stub it appends to `hooks.py`.

```python
def render_notes_sidebar():
    return ""  # TODO: render your hook fragment here


register_template_hook("layout.sidebar", render_notes_sidebar)
```

Replace the body with a `render_template(...)` call or any HTML string. The stub takes no arguments. When the slot passes context (a per-item slot passes the item), change the signature to `def render_notes_sidebar(*args, **kwargs):`, as [`feature:refine`](/cli/feature/refine) does for the stubs it writes.

## Arguments

| Argument | Description |
|----------|-------------|
| `<feature_ref>` | An editable feature, `splent_feature_notes` or `splent-io/splent_feature_notes` |
| `<slot>` | The hook slot, such as `layout.sidebar` or `nav.top_links` |
| `<function_name>` | The callback's Python name, such as `render_notes_sidebar` |

---

## What it does

1. Creates `hooks.py` with the framework imports when it does not exist.
2. Appends the function stub and the `register_template_hook("<slot>", <function_name>)` call.
3. Adds the slot to `[tool.splent.contract.provides].hooks` in `pyproject.toml`.

Only that key is edited in `pyproject.toml`. Comments, layout and every other key, `[tool.splent.contract.extensible].hooks` included, are kept. Both files are prepared before either is written, so a `pyproject.toml` that cannot be edited safely leaves `hooks.py` as it was.

## Special cases

- **The feature is in neither place it is looked up**, the workspace root (`<workspace>/<feature_name>/`) and then `.splent_cache/features/<namespace>/<feature_name>/`.
  ```
  ❌ Editable feature not found: <name>
     Looked in <workspace path> and <cache path>.
     Create it with 'splent feature:create <ns>/<name>', or run 'splent feature:unlock <name>' to edit a pinned one.
  ```

## Requirements

- A selected product (`SPLENT_APP`).
- An editable feature, without an `@version` suffix. Versioned snapshots are immutable.
- A slot and a function name not yet used in `hooks.py`.
- A `<function_name>` that is a valid Python identifier and not a keyword, and a `<slot>` without quotes, backslashes or spaces. Both are checked before any file is written.

## See also

- [`feature:hooks`](/cli/feature/hooks). List the current hooks
- [`feature:hook:remove`](/cli/feature/hook-remove). Remove a hook
- [Template system](/framework/template-system). Slot naming conventions
