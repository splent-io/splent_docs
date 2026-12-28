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

`spl:info` shows where the model of a product line is read from, the pin that identifies it, and which products derive from it. [`spl:list`](/cli/spl/list) lists every line the workspace knows.

```bash
splent spl:info sample_splent_spl
```

```
SPL info
Name        : sample_splent_spl
Description : Sample SPLENT app, the product line the tutorials use
Editing     : (no working copy)
Cache       : /workspace/.splent_cache/spls/sample_splent_spl@v4
Reading     : /workspace/.splent_cache/spls/sample_splent_spl@v4/sample_splent_spl.uvl
Features    : 17

Mirror      : uvlhub.io
DOI         : 10.5281/zenodo.23076870
Concept DOI : 10.5281/zenodo.18873371
Version     : v4
File        : sample_splent_spl.uvl
URL         : https://www.uvlhub.io/doi/10.5281/zenodo.23076870/files/raw/sample_splent_spl.uvl/

Pinned by
  my_first_app  v4

Status      : available offline
```

It runs in detached mode, with no product selected. A leading `SPLENT_APP=` runs [one command detached](/cli/product/select#another-product-for-one-command) and keeps your selection.

---

## Reading the output

| Lines | What they tell you |
|-------|--------------------|
| `Editing`, `Cache`, `Reading` | The working copy, the cache directory a download would use, and the file read right now |
| `Features` | How many features the model declares, when the file is on disk |
| `Mirror` to `URL` | The pin. It comes from the working copy, the products that pin the line, the cache and, last, the pin the CLI ships |
| `Pinned by` | The products of the workspace that derive from it, and at which version |

| Status | What to do |
|--------|------------|
| `available offline` | Nothing. The model is on disk |
| `not downloaded, run splent spl:fetch <name>` | Run [`spl:fetch`](/cli/spl/fetch) |
| `no model and no DOI` | Record a DOI with [`spl:pin`](/cli/spl/pin), or start the model with [`spl:create`](/cli/spl/create) |

See [Where a model lives](/cli/spl#where-a-model-lives).
