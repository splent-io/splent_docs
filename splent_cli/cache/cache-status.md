---
layout: default
title: cache:status
parent: Cache
grand_parent: SPLENT CLI
permalink: /cli/cache/status
nav_order: 1
---

# cache:status
{: .no_toc }

## Introduction

`cache:status` lists every feature you have on disk, the pinned snapshots in `.splent_cache/features/` and the editable checkouts at the workspace root, grouped by feature. Run it for an overview before you prune or clear the cache.

```bash
splent cache:status
```

```
Feature cache · 3 feature(s), 4 total entries:

  splent_io/splent_feature_cache
    └── @v1.2.7 (pinned)

  splent_io/splent_feature_notes
    └── @v1.2.7 (pinned)

  splent_io/splent_feature_reports
    ├── @v1.2.7 (pinned)
    └── editable (workspace root)
```

---

## Reading the labels

| Label | Entry |
|-------|-------|
| `@<version> (pinned)` | A read-only snapshot in the cache |
| `editable (workspace root)` | A writable checkout at the workspace root |
| `editable (cache)` | A cache entry without a version suffix, which the CLI does not create |

Within a feature, `editable (cache)` comes first, then the snapshots in semver order, then the checkout at the workspace root.
