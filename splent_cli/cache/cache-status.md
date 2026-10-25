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

Lists every feature entry, the pinned snapshots in `.splent_cache/features/` and the editable checkouts at the workspace root, grouped by feature. Run it for an overview before pruning or clearing the cache.

---

## Example

```
splent cache:status
```

```
Feature cache — 7 feature(s), 8 total entries:

  splent_io/splent_feature_notes
    └── @v1.2.7 (pinned)

  splent_io/splent_feature_reports
    ├── @v1.2.7 (pinned)
    └── editable (workspace root)

  splent_io/splent_feature_cache
    └── @v1.2.7 (pinned)
```

## Labels

| Label | Entry |
|-------|-------|
| `@<version> (pinned)` | A read-only snapshot in the cache |
| `editable (workspace root)` | A writable checkout at the workspace root |
| `editable (cache)` | A cache entry without a version suffix, which the CLI does not create |

Within a feature, `editable (cache)` comes first, then the snapshots in semver order, then the workspace root checkout.
