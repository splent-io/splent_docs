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

Show all entries in the feature cache, grouped by feature and labelled as editable or versioned.

---

## Usage

```
splent cache:status
```

### Example output

```
Feature cache — 3 feature(s), 7 total entries:

  splent_io/splent_feature_auth
    ├── editable
    └── @v1.2.0

  splent_io/splent_feature_redis
    ├── editable
    ├── @v1.0.0
    └── @v1.2.0

  splent_io/splent_feature_mail
    └── @v1.2.0
```

---

## Description

Reads `.splent_cache/features/` and prints every cached entry grouped under its base feature name. Entries without `@` in their directory name are shown as `editable`; entries with `@version` are shown as versioned snapshots.

Useful as a quick overview before running `cache:prune`, `cache:clear`, or `cache:outdated`.
