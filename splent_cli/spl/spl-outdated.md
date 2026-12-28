---
layout: default
title: "spl:outdated"
parent: SPL
grand_parent: SPLENT CLI
permalink: /cli/spl/outdated
nav_order: 13
---

# spl:outdated
{: .no_toc }

`spl:outdated` lists the products pinned to an older model than one that exists. Move a product forward with [`spl:pin`](/cli/spl/pin).

```bash
splent spl:outdated
```

```
  spl:outdated

  my_spl
  my_product               pins 2, this workspace holds 3
  my_other_product         pins 3, up to date

  2 product(s) checked, 1 behind
  Only this workspace was consulted. Add --remote to ask UVLHub.
```

| Command | Compares each pin with |
|---------|------------------------|
| `splent spl:outdated` | The model this workspace holds, the working copy or else the newest cache entry. No network |
| `splent spl:outdated --remote` | Also the newest version on UVLHub, found through the concept DOI of the product's pin, or else of the workspace model |

With `--remote`, a product that fell behind reads like this.

```
  my_product               pins 3, the line is on 5
```

It runs in detached mode, with no product selected. A leading `SPLENT_APP=` runs [one command detached](/cli/product/select#another-product-for-one-command) and keeps your selection.

---

## When it cannot tell

A product is behind only when the version labels prove it (`2` < `3` < `10`, or `v2` < `v10`). When they do not, the product is counted under "could not be determined", never as up to date.

| Line | Means |
|------|-------|
| `pins <v>, this workspace holds <v>, could not tell which is newer` | The labels are not numbers |
| `pins <v>, other products pin <v>, could not tell which is newer` | Nothing is held locally and products pin different models |
| `pins <v>, no concept DOI so the line cannot be checked` | `--remote` with no concept DOI. Record one with `spl:pin --concept-doi` |
| `pins <v>, UVLHub did not say what the newest version is` | `--remote`, and UVLHub's answer did not name the newest version |
| `no DOI recorded, run splent spl:pin` | The product names the line but pins no DOI |

An unreachable UVLHub, or an answer other than 200, fails the command.
