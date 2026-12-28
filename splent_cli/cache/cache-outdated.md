---
layout: default
title: cache:outdated
parent: Cache
grand_parent: SPLENT CLI
permalink: /cli/cache/outdated
nav_order: 6
---

# cache:outdated
{: .no_toc }

`cache:outdated` lists the products that declare an older version of a feature than the newest one in your local cache. It only reads. To move a product to another version, use [`feature:attach`](/cli/feature/attach).

```bash
splent cache:outdated
```

```
Outdated features (2):

  my_first_app  splent_io/splent_feature_cache  v1.0.0 → v1.2.7
  my_first_app  splent_io/splent_feature_notes  v1.0.0 → v1.2.7
    also cached: v1.0.5
```

`also cached` lists the other cached versions. When nothing is behind, it prints `✅ All products are on the latest cached version.`

---

## How versions compare

- It reads `features`, `features_dev` and `features_prod`, and compares each version with the snapshots of the same namespace. A fork is never compared with `splent_io`.
- Versions compare as semver, without the `v` prefix. One that does not parse only compares for equality.
- An editable feature is listed as `(editable)` when snapshots of it are cached.
