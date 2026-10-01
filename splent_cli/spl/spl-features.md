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

List all features defined in an SPL's UVL model.

---

## Usage

```
splent spl:features <spl_name> [--no-root]
```

Requires **detached mode** (no product selected).

---

## Options

| Option | Description |
|--------|-------------|
| `--no-root` | Do not print the root feature. |

---

## Description

Resolves the model (working copy, then cache, then UVLHub by DOI, see
[Where a model lives](/cli/spl#where-a-model-lives)), parses it and prints
every feature name in the model, sorted alphabetically, the root marked `(root)`. Use this
to explore what features a line offers before configuring a product from it.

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

---

## See also

- [`spl:info`](/cli/spl/info). Where the model lives
- [`spl:deps`](/cli/spl/deps). What a feature requires
