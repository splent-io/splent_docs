---
layout: default
title: "spl:info"
parent: SPL
grand_parent: SPLENT CLI
permalink: /cli/spl/info
nav_order: 2
---

# spl:info
{: .no_toc }

Show UVL configuration and the resolved local path for the active product.

---

## Usage

```
splent spl:info
```

---

## Description

Reads the SPL metadata from `splent_catalog/{spl}/metadata.toml` and displays the DOI, mirror, filename, and resolved UVL path. Useful for verifying the SPL setup before running other `spl:*` commands.
