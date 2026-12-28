---
layout: default
title: cache:versions
parent: Cache
grand_parent: SPLENT CLI
permalink: /cli/cache/versions
nav_order: 3
---

# cache:versions
{: .no_toc }

`cache:versions` lists every cache entry of one feature, editable and versioned, in semver order. It reads `.splent_cache/features/<namespace>/` and contacts no remote.

```bash
splent cache:versions splent_io/splent_feature_notes
```

```
Cache entries for splent_io/splent_feature_notes:
  editable  (no version)
  @v1.0.0
  @v1.2.7
```

Name the feature as `namespace/feature_name`. `splent-io/splent_feature_notes` works too. A version suffix is ignored.

```
ℹ️  Ignoring '@v1.0.0', cache:versions lists every cached version.
```

---

## Errors

| Situation | Result |
|-----------|--------|
| No namespace, an empty namespace or name, `.`, or a name with a slash, a backslash or `..` | `❌ Use format: namespace/feature_name`, exit 1 |
| The namespace is not in the cache | `⚠️  Namespace '<namespace>' not found in cache.` |
| The feature has no entries | `⚠️  No cache entries found for <namespace>/<feature>.` |
