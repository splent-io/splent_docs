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

Counts and lists the valid feature selections of an SPL's UVL model, with flamapy. It also shows which features are core and which are dead, which usually points at a contradictory constraint. It runs in **detached mode** (no product selected).

---

## Example

```
splent spl:configurations sample_splent_spl --count
```

## Options

| Option | Description |
|--------|-------------|
| `--count` | Show the total and the core, dead and optional features, without the list. |
| `--with-sat` | Force the PySAT backend, which helps in some environments. |

---

## What it shows

| Part | Content |
|------|---------|
| Header | The model, its feature count and `N valid configuration(s)` |
| Core (always present), in green | Features every configuration has |
| Dead (never selectable), in red | Features no configuration can have |
| Optional | Everything else |
| Configurations | Smallest first, each sized as `base` (core only) or `+N` optional features |

More than 50 configurations asks before listing. More than 200 are never listed, so use `--count` or add constraints.

## Requirements

- `flamapy` with PySAT support, installed with `pip install splent_cli[uvl]`.
