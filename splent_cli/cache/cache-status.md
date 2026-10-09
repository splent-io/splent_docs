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

Show all feature entries (pinned snapshots in the cache and editable features at the workspace root).

---

## Usage

```
splent cache:status
```

### Example output

```
Feature cache — 7 feature(s), 8 total entries:

  splent_io/splent_feature_auth
    └── @v1.2.7 (pinned)

  splent_io/splent_feature_profile
    ├── @v1.2.7 (pinned)
    └── editable (workspace root)

  splent_io/splent_feature_redis
    └── @v1.2.7 (pinned)
```

---

## Description

Reads both `.splent_cache/features/` (pinned snapshots) and the workspace root (editable features matching `splent_feature_*`). Entries are grouped under their base feature name and labelled. Within each feature, a legacy editable cache copy comes first, then pinned snapshots in semver order, then the workspace root copy.

- **`@version (pinned)`**. Read-only versioned snapshot in the cache
- **`editable (workspace root)`**. Writable development copy at the workspace root
- **`editable (cache)`**. Legacy editable copy in the cache (from older workflow)

Useful as a quick overview before running `cache:prune`, `cache:clear`, or `cache:outdated`.
