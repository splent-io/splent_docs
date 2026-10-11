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

Shows everything the workspace knows about one SPL model, where it would be read from, what pin it has and which products derive from it. It runs in **detached mode**.

---

## Example

```
splent spl:info sample_splent_spl
```

---

## What it shows

| Group | What it tells you |
|-------|-------------------|
| `Editing`, `Cache`, `Reading` | Where the model would be read from now, and where a download would land |
| `Mirror`, `DOI`, `Concept DOI`, `Version`, `File`, `URL` | The pin, merged from the working copy's `metadata.toml`, the products that pin it, the cache and, last, the pin the CLI ships for `sample_splent_spl` |
| `Pinned by` | The products of the workspace that derive from it, and at which version |
| `Description` | When one is recorded |
| `Features` | The count parsed from the model, when the file is on disk |

The last line is the status.

| Status | Meaning |
|--------|---------|
| `available offline` | The model is there |
| `not downloaded, run splent spl:fetch <spl_name>` | There is a DOI, so [`spl:fetch`](/cli/spl/fetch) will get it |
| `no model and no DOI` | Nothing resolves it until a product records the DOI with [`spl:pin`](/cli/spl/pin) or you create the model with [`spl:create`](/cli/spl/create) |

## See also

- [`spl:list`](/cli/spl/list) lists every model the workspace knows.
