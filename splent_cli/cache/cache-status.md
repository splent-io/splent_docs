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

`cache:status` lists every feature you have on disk, both the pinned snapshots in `.splent_cache/features/` and the editable checkouts at the workspace root.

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

| Label | Entry |
|-------|-------|
| `@<version> (pinned)` | A read-only snapshot in the cache |
| `editable (workspace root)` | A writable checkout at the workspace root |
| `editable (cache)` | A cache entry without a version suffix, which the CLI does not create |

Within a feature, `editable (cache)` comes first, then the snapshots in semver order, then the checkout at the workspace root.
