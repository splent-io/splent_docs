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

Lists every cache entry of one feature, editable and versioned, from `.splent_cache/features/<namespace>/`. It contacts no remote.

---

## Example

```
splent cache:versions splent_io/splent_feature_notes
```

```
Cache entries for splent_io/splent_feature_notes:
  editable  (no version)
  @v1.0.0
  @v1.2.7
```

Versions are listed in semver order, so `v1.2.0` comes before `v1.10.0`.

## Arguments

| Argument | Description |
|----------|-------------|
| `FEATURE` | `namespace/feature_name`, such as `splent_io/splent_feature_notes`. `splent-io/...` works too. |

- A name without a namespace is refused with `❌ Use format: namespace/feature_name`, and so is an empty namespace or name, `.`, or one containing a slash, a backslash or `..`.
- A version suffix is ignored with `ℹ️  Ignoring '@v1.0.0', cache:versions lists every cached version.`
