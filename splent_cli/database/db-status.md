---
layout: default
title: db:status
parent: Database
grand_parent: SPLENT CLI
permalink: /cli/database/status
nav_order: 4
---

# db:status
{: .no_toc }

Show the current migration status for all tracked features.

---

## Usage

```
splent db:status
```

---

## Description

Queries the `splent_migrations` table and prints a summary of the last applied migration for each feature.

### Example output

```
📊 Migration Status

  Feature                      Last Migration
  ---------------------------  ----------------------------------------
  splent_feature_auth          6f4ca1711119
  splent_feature_confirmemail  a3d92b881234
  splent_feature_profile       (none)
  splent_feature_reset         b7e01c994512
```

A `(none)` value means the feature is tracked but no migration has been applied yet.

---

## Requirements

- `SPLENT_APP` must be set.
- The database must be reachable.
- The `splent_migrations` table must exist (created automatically by `MigrationManager` on app startup).
