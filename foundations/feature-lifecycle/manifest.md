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

The manifest records the known state of each feature of the product. Its format, and which operation changes what, are in [Feature state](/foundations/sources-of-truth/feature-state).
{: .fs-4 .fw-300 }

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

---

## Inspecting it

```bash
splent feature:status
```

```
  Feature status — my_first_app
  ─────────────────────────────────────────────────────────────────────────────
  Feature                                        Mode      Progress   State
  ─────────────────────────────────────────────────────────────────────────────
  splent_io/splent_feature_notes@v1.5.8          pinned    ●─●─●─●   active
  splent_io/splent_feature_shop@v1.6.0           pinned    ●─●─●─●   active
  splent_io/splent_feature_cache@v1.5.6          pinned    ●─●─○─○   installed
  splent_io/splent_feature_mailer@v1.3.6         pinned    ●─○─○─○   declared

  ─────────────────────────────────────────────────────────────────────────────
  Progress: declared → installed → migrated → active
  Modes:    pinned = versioned release   editable = local development
```

Only features declared in the current `pyproject.toml` are shown. Entries left over from earlier versions of a feature are hidden.

---

## Cleanup

An upgrade to a new version leaves the old entry behind. `splent product:resolve` cleans up in two steps.

1. It removes the entries of features no longer in `pyproject.toml`.
2. It gives every declared feature at least a *declared* entry.

---

## See also

- [States](/foundations/feature-lifecycle/states). What each state means
- [`feature:status`](/cli/feature/status). Inspect the manifest
- [`product:resolve`](/cli/product/resolve). Sync the symlinks and clean stale entries
