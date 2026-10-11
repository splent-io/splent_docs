---
layout: default
title: feature:impact
parent: Feature Discovery
grand_parent: SPLENT CLI
permalink: /cli/feature/impact
nav_order: 8
---

# feature:impact
{: .no_toc }

Shows what a feature depends on and what depends on it, directly and transitively, from the product's UVL constraints. Run it before you remove a feature, to see what would break, or before you add one, to see what it pulls in.

---

## Example

```bash
splent feature:impact auth
```

```
  feature:impact — auth
  Product: my_first_app
  UVL:     sample_splent_spl.uvl

  Depends on
    (none) — this feature is independent

  Depended on by
    ← confirmemail  (direct)
    ← notes  (direct)
      ← notes_tags  (transitive)
    ← profile  (direct)
    ← reset  (direct)

  Removing auth would break 5 feature(s).
```

A feature that nothing depends on is safe to remove.

```
  feature:impact — notes_tags
  Product: my_first_app
  UVL:     sample_splent_spl.uvl

  Depends on
      → auth  (transitive)
    → notes  (direct)

  Depended on by
    (none) — safe to remove

  Removing notes_tags has no impact on other features.
```

A **direct** dependency is a constraint in the UVL model (`notes_tags => notes`). A **transitive** one comes through the graph (`notes_tags => notes => auth`).

## Options

| Argument | Description |
|----------|-------------|
| `<feature>` | A short name (`auth`) or the package name (`splent_feature_auth`). |

---

## What it reads

**The model.** The product's SPL model (`[tool.splent].spl`), found offline, in the working copy `splent_spl_<name>/` first, then in the cache `.splent_cache/spls/<name>@<version>/`. A product that sets `[tool.splent.uvl].file` reads `<product>/uvl/<file>`. With no model on disk it stops with `No UVL file found — cannot compute impact.`, so run [`spl:fetch`](/cli/spl/fetch) first.

**The features.** Only the features the product declares take part. `[tool.splent].features` always, plus `features_dev` or `features_prod` as `SPLENT_ENV` says (`development` and `production` work too). With `SPLENT_ENV` unset only `features` is read, as at runtime, and naming a feature declared only in `features_dev` or `features_prod` prints `'<feature>' is not declared in this product.` and exits 1. The product's `.env` normally sets it. [`feature:xray`](/cli/feature/xray) and [`feature:install`](/cli/feature/install) assume `dev` instead.

## Requirements

- A selected product (`SPLENT_APP`).
