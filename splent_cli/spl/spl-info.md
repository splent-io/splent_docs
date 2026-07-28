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
| `Mirror`, `DOI`, `Concept DOI`, `Version`, `File`, `URL` | The pin, merged from every place that records one |
| `Pinned by` | Which products in the workspace derive from it, and at which version |

`Features` is the count parsed out of the model, and only appears when the
file is on disk.

The status line at the end is one of three things.

- `available offline`. The model is there, nothing to do.
- `not downloaded`. There is a DOI, so [`spl:fetch`](/cli/spl/fetch) will
  get it.
- `no model and no DOI`. Nothing can resolve it. When a legacy
  `splent_catalog` entry still describes the SPL, the command names
  [`spl:migrate-catalog`](/cli/spl/migrate-catalog), because the DOI is
  almost certainly sitting there unmigrated rather than lost.

---

## See also

- [`spl:list`](/cli/spl/list). Every model this workspace knows
- [`spl:pin`](/cli/spl/pin). Record the DOI in a product
