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

Lists the products that use an older version of a feature than the newest one in the local cache. It only reads. To move a product to another version, use [`feature:attach`](/cli/feature/attach).

---

## Example

```
splent cache:outdated
```

```
Outdated features (2):

  sample_splent_app  splent_io/splent_feature_redis  v1.0.0 → v1.2.7
  sample_splent_app  splent_io/splent_feature_auth  v1.0.0 → v1.2.7
    also cached: v1.0.5
```

---

## What it does

It compares the version each product declares in `features`, `features_dev` or `features_prod` with the versioned snapshots in `.splent_cache/features/` of the same namespace, so a fork under another namespace is never judged against `splent_io`.

- Versions compare as semver, with the `v` prefix stripped. A version that does not parse only compares for equality.
- A product that declares a feature editable (no version) is listed too, with `(editable)`, whenever snapshots of it are cached.
- `also cached` lists the other cached versions, in semver order.
