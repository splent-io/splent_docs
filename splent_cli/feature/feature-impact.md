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

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`feature:impact` tells you what a change to a feature breaks.

| Question | Command |
|----------|---------|
| What breaks in this product if I take the feature out? | [`splent feature:impact notes`](#in-this-product) |
| What breaks in every product if I release this version? | [`splent feature:impact notes --products`](#across-products) |

---

## Taking a feature out of this product
{: #in-this-product }

```bash
splent feature:impact notes
```

```
  feature:impact · notes
  Product: my_product
  UVL:     my_spl.uvl

  Depends on
    (none), this feature is independent

  Depended on by
    ← followers  (direct)
    ← notes_tags  (direct)
    ← reports  (direct)
      ← pdf_export  (transitive)

  Removing notes would break 4 feature(s).
```

A **direct** dependency is a constraint in the model, such as `pdf_export => reports`. A **transitive** one goes through another feature, as in `pdf_export => reports => notes`.

When you can remove it safely, you read this.

```
  Depended on by
    (none), safe to remove

  Removing pdf_export has no impact on other features.
```

Only the features the product declares count, `features` plus `features_dev` or `features_prod` as `SPLENT_ENV` says. The product's `.env` normally sets it. When it is unset, only `features` is read.

The model comes from the working copy `splent_spl_<name>/`, else from `.splent_cache/spls/<name>@<version>/`. If the product sets `[tool.splent.uvl].file`, it is `<product>/uvl/<file>`.

---

## Which products a release would break
{: #across-products }

`--products` builds each product that uses the feature with your version of it, and runs its checks and its tests.

```bash
splent feature:impact notes --products
```

It takes your working copy, or the newest release if you have none. The products are the ones in your workspace and in the marketplace. Your files are not changed, since each product is built in its own containers, removed at the end.

To test a release that already exists, name it.

```bash
splent feature:impact session_filesystem --products --to v1.3.1
```

```
  feature:impact  session_filesystem, v1.3.1
  4 product(s) to test, 2 at a time

  2 product(s) failed. Running them as they are, to know whether they failed already
  Running 2 of them again with the version, to be sure

  Product                 Now     UVL and contracts  Install  Migrations  Tests  Verdict
  team_wiki               v1.2.0  pass               pass     pass        FAIL   broken
    lessons test_attachments.py::test_the_refusal_looks_like_a_file_that_does_not_exist and 1 more
  labs_wiki               v1.2.0  pass               pass     pass        FAIL   broken
    auth test_login_throttle.py::test_the_wait_is_within_the_window and 2 more
  my_shop                 v1.3.0  pass               pass     pass        pass   safe
  research_portal_online  v1.3.0  pass               pass     pass        pass   safe
```

### Reading the verdict
{: #verdicts }

| Verdict | Means | What to do |
|---------|-------|------------|
| `safe` | It passes with the new version | Nothing |
| `broken` | It passed before and fails with the new version | Look at the line below it, which names the check or the test |
| `already failing` | It fails with the version it has now too | Tell whoever maintains the product |
| `not tested` | The lab could not try it, and says why | Fix that, or test the product by hand |

A test that fails once and passes when run again is named, but does not count.

### When the version changes the framework
{: #framework-moved }

If the version needs a newer framework than the product pins, the line below the product says it.

```
  team_wiki               v1.2.0  pass               pass     pass        FAIL   broken
    auth test_login_throttle.py::test_the_wait_is_within_the_window and 2 more
    ⚠ splent_framework moved from 1.18.2 to 1.38.0, splent_feature_session_filesystem 1.3.1 needs >=1.30.0
```

What fails there may come from the framework and not from the feature. Move the product to that framework first and run the command again.

### Exit code, logs and time

It exits 0 when every product is `safe`, and 1 otherwise. The full output is in `.splent_cache/impact/<feature>/<date>/`.

Each product takes from one to several minutes and about 3 GB of memory. Try one first with `--product`, or one kind of test with `--level`.

---

## Reference

Without `--products` it needs a selected product (`SPLENT_APP`). With it, Docker running and Internet.

| Argument | Description |
|----------|-------------|
| `FEATURE_REF` | A short name (`notes`) or a package name (`splent_feature_notes`) |

| Option | Description |
|--------|-------------|
| `--products` | Test every product that uses the feature. The options below go with it |
| `--to VERSION` | The release to test. Default, your working copy, or the newest release without one |
| `--product NAME` | Test this product only. Can be repeated |
| `--level` | `unit`, `integration` or `functional`. Can be repeated. Default, the three |
| `-j`, `--jobs N` | Products at a time. Default, one for every eight CPUs, up to 4, while they fit in the free memory |
| `--json` | Print the result as JSON |

Both messages exit 1.

| Message | What to do |
|---------|------------|
| `No UVL file found` | Fetch the model with [`spl:fetch`](/cli/spl/fetch) |
| `'<feature>' is not declared in this product.` | Check the name, and that `SPLENT_ENV` selects the list that declares it |

---

## See also

- [Testing a whole product line](/foundations/testing-a-line) and [`spl:test`](/cli/spl/test) test the products a line allows, exist or not.
- [`feature:order`](/cli/feature/order) shows the load order the same constraints give.
- [`feature:remove`](/cli/feature/remove) removes a feature from the product.
