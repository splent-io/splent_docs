---
layout: default
title: Cache
parent: SPLENT Framework
permalink: /framework/cache
nav_order: 20
---

# Cache
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

Keep a value that is slow to make, such as a chart or the numbers of a dashboard. The cache uses the product's Redis when there is one and memory otherwise.

```python
from splent_framework.cache import feature_cache

cache = feature_cache(__name__)


def chart(report_id):
    image = cache.get(f"chart:{report_id}")
    if image is None:
        image = draw_chart(report_id)
        cache.set(f"chart:{report_id}", image, ttl=3600)
    return image
```

Keys live under your feature's name. `chart:7` of the reports feature is stored as `reports:chart:7`.

---

## Methods

| Call | Does |
|------|------|
| `get(key)` | Returns bytes, or `None` for a miss |
| `set(key, value, ttl=None)` | Keeps bytes or text for `ttl` seconds. Without a `ttl` it stays until it is pushed out |
| `delete(key)` | Forgets it |
| `get_json(key)`, `set_json(key, value, ttl=None)` | The same for anything JSON can hold. Invalid JSON reads as a miss |
| `add(key, value, ttl=None)` | Sets the key only when it is not there, and returns whether it did |
| `available` | `False` for a [shared cache](#sharing-a-value-across-workers-only) without Redis |

The cache never fails your request. When Redis does not answer, a read is a miss and a write is skipped. Each kind of failure is logged once.

## Building once for every worker

```python
if cache.add("rebuilding", "1", ttl=600):
    try:
        rebuild_dashboard()
    finally:
        cache.delete("rebuilding")
```

With Redis, `add` holds across every worker, so only one of them rebuilds. If Redis does not answer, `add` returns `True` and your code builds.

## Sharing a value across workers only

```python
cache = feature_cache(__name__, shared=True)
```

Use `shared=True` for a value that must be the same in every worker. It is kept only in Redis. Without Redis nothing is kept, and you make the value each time.

## Where values are kept

| The product | Values live in |
|-------------|----------------|
| Has a Redis cache (`REDIS_CACHE_URL`, set by the feature that runs Redis) | Redis, shared by every worker |
| Has none | A dictionary in each process, 1,000 entries at most, the coldest out first |
| Runs its tests (`TESTING`) | Always the dictionary. `clear_memory()` empties it |

For files you cannot make again, use [Storage](/framework/storage).
