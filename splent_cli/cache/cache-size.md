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

`cache:size` shows how much disk `.splent_cache/features/` takes, per namespace and per entry. To free space, use [`cache:prune`](/cli/cache/prune) or [`cache:clear`](/cli/cache/clear).

```bash
splent cache:size
```

```
  splent_io  29.0 MB
    ├── splent_feature_cache  @v1.2.7  9.7 MB
    ├── splent_feature_notes  @v1.0.0  6.4 MB
    ├── splent_feature_notes  @v1.2.7  6.5 MB
    └── splent_feature_reports  @v1.2.7  6.4 MB

  Total: 29.0 MB
```

An entry without a version shows as `editable`.
