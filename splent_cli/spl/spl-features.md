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

## Introduction

`spl:features` lists every feature of a product line's model, sorted, with the root marked. Use it to see what a line offers before you configure a product from it.

```bash
splent spl:features sample_splent_spl
```

```
SPL features
SPL      : sample_splent_spl
UVL      : /workspace/.splent_cache/spls/sample_splent_spl@v4/sample_splent_spl.uvl
Features : 17

- admin
- auth
- confirmemail
- mail
- mailhog
- nginx
- phpmyadmin
- profile
- public
- redis
- reset
- sample_splent_spl  (root)
- session_filesystem
- session_redis
- session_type
- settings
- theme
```

The model is read from the working copy, else the cache, else downloaded from UVLHub, as [Where a model lives](/cli/spl#where-a-model-lives) explains.

---

## Leaving out the root

```bash
splent spl:features sample_splent_spl --no-root
```

The root is the line itself, not a feature you select. `--no-root` drops it from the list. The `Features` count still includes it.

---

## Requirements

- Detached mode, with no product selected. A leading `SPLENT_APP=` runs [one command detached](/cli/product/select#another-product-for-one-command) and keeps your selection.
- `flamapy`, to parse the model. The CLI container has it. Elsewhere, `pip install splent_cli[uvl]`.

---

## See also

- [`spl:deps`](/cli/spl/deps) shows what a feature requires.
- [`spl:info`](/cli/spl/info) shows where the model lives.
