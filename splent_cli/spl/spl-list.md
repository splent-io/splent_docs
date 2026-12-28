---
layout: default
title: "spl:list"
parent: SPL
grand_parent: SPLENT CLI
permalink: /cli/spl/list
nav_order: 2
---

# spl:list
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`spl:list` shows every product line your workspace can name, where each would be read from and the version it is pinned to.

```bash
splent spl:list
```

```
  SPL models (1)

  sample_splent_spl  not fetched  v4
                     Sample SPLENT app, the product line the tutorials use
```

| State | Meaning |
|-------|---------|
| `editing` | A working copy holds the model, and it wins over everything else |
| `cached` | The model is in `.splent_cache/spls/`, so it reads offline |
| `not fetched` | A DOI is recorded, so [`spl:fetch`](/cli/spl/fetch) can download it |
| `no model` | Nothing on disk and no DOI, so nothing can read it |

A line is listed when it has a working copy (`splent_spl_*/`), a cache entry, a product that pins it, or a pin shipped with the CLI, as `sample_splent_spl` has.

---

## Requirements

- Detached mode, with no product selected. A leading `SPLENT_APP=` runs [one command detached](/cli/product/select#another-product-for-one-command) and keeps your selection.

---

## See also

- [`spl:info`](/cli/spl/info) shows everything about one line.
- [`spl:outdated`](/cli/spl/outdated) shows which products fell behind.
