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
$ splent spl:deps profile sample_splent_spl

SPL deps
SPL      : sample_splent_spl
UVL      : /workspace/.splent_cache/spls/sample_splent_spl@<version>/sample_splent_spl.uvl
Features : <n>

Dependencies of 'profile' (features it requires):
- auth
```

What requires `auth`.

```
splent spl:deps auth sample_splent_spl --reverse
```

## Options

| Argument / Option | Description |
|-------------------|-------------|
| `<feature>` | The feature's name in the model, as constraints use it (`profile`), or its package (`splent_feature_profile`). |
| `<spl_name>` | The SPL. |
| `--reverse` | Show which features require the given one. |

`- (none)` means the feature is in the model and requires nothing, or nothing requires it.

## Special cases

- **A name the model does not have.** It exits 1. When no name is close, the second line reads `  List them with: splent spl:features <spl>`.
  ```
    'profle' is not a feature of sample_splent_spl.
    Did you mean profile?
  ```
