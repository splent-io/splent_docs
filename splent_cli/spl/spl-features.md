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
$ splent spl:features sample_splent_spl

SPL features
SPL      : sample_splent_spl
UVL      : /workspace/.splent_cache/spls/sample_splent_spl@<version>/sample_splent_spl.uvl
Features : <n>

- admin
- auth
- confirmemail
...
- reset
- sample_splent_spl  (root)
- session_filesystem
...
```

## Options

| Option | Description |
|--------|-------------|
| `--no-root` | Do not print the root feature. |

## See also

- [`spl:info`](/cli/spl/info) shows where the model lives.
- [`spl:deps`](/cli/spl/deps) shows what a feature requires.
