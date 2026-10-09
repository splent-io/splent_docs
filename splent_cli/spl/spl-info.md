---
layout: default
title: "spl:info"
parent: SPL
grand_parent: SPLENT CLI
permalink: /cli/spl/info
nav_order: 3
---

# spl:info
{: .no_toc }

Show everything the workspace knows about one SPL model.

---

## Usage

```
splent spl:info <spl_name>
```

Requires **detached mode**.

---

## Description

Answers three questions at once, which is why the output is grouped the
way it is.

| Group | What it tells you |
|-------|-------------------|
| `Editing`, `Cache`, `Reading` | Where the model would be read from **right now**, and where a download would land |
| `Mirror`, `DOI`, `Concept DOI`, `Version`, `File`, `URL` | The pin, merged from every place that records one. Those are the working copy's `metadata.toml`, the products that pin it, the cache and, last, the pin the CLI ships for `sample_splent_spl` |
| `Pinned by` | Which products in the workspace derive from it, and at which version |

`Description` appears when one is recorded. `Features` is the count
parsed out of the model, and only appears when the file is on disk.

The status line at the end is one of three things.

- `available offline`. The model is there, nothing to do.
- `not downloaded, run splent spl:fetch <spl_name>`. There is a DOI, so
  [`spl:fetch`](/cli/spl/fetch) will get it.
- `no model and no DOI`. Nothing can resolve it until a product records
  the DOI with [`spl:pin`](/cli/spl/pin), or the model is created with
  [`spl:create`](/cli/spl/create).

---

## See also

- [`spl:list`](/cli/spl/list). Every model this workspace knows
- [`spl:pin`](/cli/spl/pin). Record the DOI in a product
