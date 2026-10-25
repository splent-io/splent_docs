---
layout: default
title: "spl:deps"
parent: SPL
grand_parent: SPLENT CLI
permalink: /cli/spl/deps
nav_order: 7
---

# spl:deps
{: .no_toc }

Shows what a feature requires according to the UVL constraints of a model, or with `--reverse` what requires it. It follows the `A => B` constraints transitively, so you get the full closure, not only the direct ones. It runs in **detached mode** (no product selected).

---

## Example

```
$ splent spl:deps reports my_spl

SPL deps
SPL      : my_spl
UVL      : /workspace/.splent_cache/spls/my_spl@<version>/my_spl.uvl
Features : <n>

Dependencies of 'reports' (features it requires):
- notes
```

What requires `notes`.

```
splent spl:deps notes my_spl --reverse
```

## Options

| Argument / Option | Description |
|-------------------|-------------|
| `<feature>` | The feature's name in the model, as constraints use it (`reports`), or its package (`splent_feature_reports`). |
| `<spl_name>` | The SPL. |
| `--reverse` | Show which features require the given one. |

`- (none)` means the feature is in the model and requires nothing, or nothing requires it.

## Special cases

- **A name the model does not have.** It exits 1. When no name is close, the second line reads `  List them with: splent spl:features <spl>`.
  ```
    'reprots' is not a feature of my_spl.
    Did you mean reports?
  ```
