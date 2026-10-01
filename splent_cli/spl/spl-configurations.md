---
layout: default
title: "spl:configurations"
parent: SPL
grand_parent: SPLENT CLI
permalink: /cli/spl/configurations
nav_order: 8
---

# spl:configurations
{: .no_toc }

Enumerate the valid feature selections of an SPL's UVL model.

---

## Usage

```
splent spl:configurations <spl_name> [--count] [--with-sat]
```

Requires **detached mode** (no product selected).

---

## Options

| Option | Description |
|--------|-------------|
| `--count` | Only show the total and the core, dead and optional features, not the list. |
| `--with-sat` | Force the PySAT backend (useful in some environments). |

---

## Description

Uses flamapy to count the valid feature combinations the model allows, and
prints them.

- The header gives the model, its feature count and `N valid configuration(s)`.
- **Core (always present)**, in green. Features every configuration has.
- **Dead (never selectable)**, in red. Features no configuration can have,
  which usually means a contradictory constraint.
- **Optional**. Everything else.

Then the configurations themselves, smallest first, each with its size as
`base` (core only) or `+N` optional features. More than 50 asks before
listing; more than 200 is never listed, use `--count` or add constraints.

{: .note }
Requires `flamapy` with PySAT support (`splent_cli[uvl]`). Install with `pip install splent_cli[uvl]`.
