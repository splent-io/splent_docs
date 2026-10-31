---
layout: default
title: Manifest
parent: Feature lifecycle
grand_parent: Foundations
permalink: /foundations/feature-lifecycle/manifest
nav_order: 4
---
# splent.manifest.json
{: .no_toc }

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

---

## Introduction

The manifest records where each feature of your product stands. You read it with `feature:status`. Its format, and which operation changes what, are in [Feature state](/foundations/sources-of-truth/feature-state).

```bash
splent feature:status
```

```
  Feature                                        Mode      Progress   State
  ─────────────────────────────────────────────────────────────────────────────
  splent_io/splent_feature_notes@v1.5.8          pinned    ●─●─●─●   active
  splent_io/splent_feature_shop@v1.6.0           pinned    ●─●─●─●   active
  splent_io/splent_feature_cache@v1.5.6          pinned    ●─●─○─○   installed
  splent_io/splent_feature_mailer@v1.3.6         pinned    ●─○─○─○   declared
```

Only the features of the current `pyproject.toml` are shown. `--json` prints the raw manifest.

---

## Cleaning stale entries
{: #cleanup }

An upgrade leaves the old version's entry behind. `splent product:resolve` removes the entries `pyproject.toml` does not list, and gives every declared feature at least a declared entry.

---

## See also

- [States](/foundations/feature-lifecycle/states), what each state means
- [`feature:status`](/cli/feature/status) and [`product:resolve`](/cli/product/resolve)
