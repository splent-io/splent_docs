---
layout: default
title: cache:size
parent: Cache
grand_parent: SPLENT CLI
permalink: /cli/cache/size
nav_order: 5
---

# cache:size
{: .no_toc }

Shows the disk usage of `.splent_cache/features/`, per namespace and per entry. Run it to find the snapshots worth removing with [`cache:prune`](/cli/cache/prune) or [`cache:clear`](/cli/cache/clear).

---

## Example

```
splent cache:size
```

```
  splent_io  142.3 MB
    ├── splent_feature_notes editable  8.1 MB
    ├── splent_feature_notes @v1.0.0   6.4 MB
    ├── splent_feature_notes @v1.2.7   6.5 MB
    ├── splent_feature_cache editable  12.3 MB
    └── splent_feature_cache @v1.2.7   9.7 MB

  Total: 142.3 MB
```

An entry with a version suffix shows as `@<version>`, and one without as `editable`.
