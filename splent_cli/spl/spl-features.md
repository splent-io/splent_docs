---
layout: default
title: "spl:features"
parent: SPL
grand_parent: SPLENT CLI
permalink: /cli/spl/features
nav_order: 4
---

# spl:features
{: .no_toc }

Lists every feature of an SPL's UVL model, sorted, with the root marked `(root)`. Use it to see what a line offers before configuring a product from it. The model is resolved as described in [Where a model lives](/cli/spl#where-a-model-lives). It runs in **detached mode** (no product selected).

---

## Example

```
$ splent spl:features my_spl

SPL features
SPL      : my_spl
UVL      : /workspace/.splent_cache/spls/my_spl@<version>/my_spl.uvl
Features : <n>

- cache
- followers
- landing
...
- my_spl  (root)
- notes
- reports
...
```

## Options

| Option | Description |
|--------|-------------|
| `--no-root` | Do not print the root feature. |

## See also

- [`spl:info`](/cli/spl/info) shows where the model lives.
- [`spl:deps`](/cli/spl/deps) shows what a feature requires.
