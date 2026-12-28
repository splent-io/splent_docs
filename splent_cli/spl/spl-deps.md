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

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`spl:deps` shows every feature a feature requires according to the constraints of a model, directly or through another one.

```bash
splent spl:deps confirmemail sample_splent_spl
```

```
SPL deps
SPL      : sample_splent_spl
UVL      : /workspace/.splent_cache/spls/sample_splent_spl@v4/sample_splent_spl.uvl
Features : 17

Dependencies of 'confirmemail' (features it requires):
- auth
- mail
```

---

## Finding what requires a feature

Check it before you remove a feature.

```bash
splent spl:deps auth sample_splent_spl --reverse
```

```
Reverse dependencies of 'auth' (features that require it):
- admin
- confirmemail
- profile
- reset
```

`- (none)` means there is nothing to list.

{: .note }
> Only constraints of the form `a => b` are followed. A compound one such as `a => b & c` is left out, so check those in the model itself.

---

## Reference

| Argument / Option | Description |
|-------------------|-------------|
| `<feature>` | The feature's name in the model, or its package |
| `<spl_name>` | The product line |
| `--reverse` | Show the features that require it |

A name the model does not have exits 1 with `'<feature>' is not a feature of <spl>.` and a `Did you mean ...?` line when one is close. [`spl:features`](/cli/spl/features) lists them.

It needs

- Detached mode, with no product selected. A leading `SPLENT_APP=` runs [one command detached](/cli/product/select#another-product-for-one-command) and keeps your selection.
- `flamapy`. The CLI container has it. Elsewhere, `pip install splent_cli[uvl]`.
