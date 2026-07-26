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

The manifest tracks the known state of each feature in the product. It is the source of truth for feature health.
{: .fs-4 .fw-300 }

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

---

## Inspecting the manifest

```bash
splent feature:status
```

```
  Feature status — my_first_app
  ─────────────────────────────────────────────────────────────────────────────
  Feature                                        Mode      Progress   State
  ─────────────────────────────────────────────────────────────────────────────
  splent_io/splent_feature_auth@v1.5.8           pinned    ●─●─●─●   active
  splent_io/splent_feature_public@v1.6.0         pinned    ●─●─●─●   active
  splent_io/splent_feature_redis@v1.5.6          pinned    ●─●─○─○   installed
  splent_io/splent_feature_mail@v1.3.6           pinned    ●─○─○─○   declared

  ─────────────────────────────────────────────────────────────────────────────
  Progress: declared → installed → migrated → active
  Modes:    pinned = versioned release   editable = local development
```

Only features declared in the current `pyproject.toml` are shown. Stale entries are hidden.

---

## Cleanup

When upgrading features to a new version, old manifest entries become stale. `splent product:resolve` automatically does two things.

1. Removes entries for features no longer in `pyproject.toml`
2. Ensures every current feature has at least a "declared" entry

---

## Format reference

For the full field reference and update rules, see [Feature state (splent.manifest.json)](/foundations/sources-of-truth/feature-state).

---

## See also

- [States](/foundations/feature-lifecycle/states). What each state means
- [`feature:status`](/cli/feature/status). CLI command to inspect the manifest
- [`product:resolve`](/cli/product/resolve). Sync symlinks and clean stale entries
