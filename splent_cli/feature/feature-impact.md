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

## Introduction

`feature:impact` shows what a feature depends on and what depends on it, directly and transitively, read from your product's UVL constraints. Run it before you remove a feature, to see what would break, or before you add one, to see what it pulls in.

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

It answers two questions.

| Question | Command |
|----------|---------|
| What breaks in this product if I take the feature out? | `splent feature:impact notes` |
| What breaks in every product if I release this version? | [`splent feature:impact notes --products`](#across-products) |

A **direct** dependency is a constraint in the model, such as `pdf_export => reports`. A **transitive** one comes through the graph, as in `pdf_export => reports => notes`.

---

## Checking that a feature is safe to remove

```bash
splent feature:impact pdf_export
```

```
  Depends on
      → notes  (transitive)
    → reports  (direct)

  Depended on by
    (none), safe to remove

  Removing pdf_export has no impact on other features.
```

Nothing depends on `pdf_export`, so removing it breaks nothing. What it depends on stays in the product.

---

## Which products a release would break
{: #across-products }

You changed `notes` and you want to release it. Other products use it, and you would rather know now than when they update. `--products` puts each one together with your version, runs its checks and its tests, and gives a verdict.

```bash
splent feature:impact notes --products
```

It takes your working copy of the feature, or the newest release if you have none. The products are the ones in your workspace and the ones in the marketplace. Nothing of yours is changed, because each product is built in containers of its own, removed at the end.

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
| `already failing` | It fails with the version it has now too | It is not your change. Tell whoever maintains the product |
| `not tested` | The lab could not try it, and says why | Fix that, or test the product by hand |

A product that fails is run again as it is today, which tells `broken` from `already failing`. If the failure is new, it is run once more with the new version. A test that fails one time and passes the next with the same code fails at random, so it is named but it does not count.

It exits 0 when every product is `safe`, and 1 otherwise. The full output of each product is in `.splent_cache/impact/<feature>/<date>/`.

Each product takes from one to several minutes and about 3 GB of memory. Try one first with `--product`, or one kind of test with `--level`.

---

## What it reads

Only the features your product declares take part, `[tool.splent].features` plus `features_dev` or `features_prod` as `SPLENT_ENV` says. With `SPLENT_ENV` unset only `features` is read, as at runtime. The product's `.env` normally sets it.

The model is your product's SPL model, read offline, from the working copy `splent_spl_<name>/` first and then from `.splent_cache/spls/<name>@<version>/`. A product that sets `[tool.splent.uvl].file` reads `<product>/uvl/<file>`.

---

## Reference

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
| `--json` | Print the result as JSON, for a script |

| Message | What to do |
|---------|------------|
| `No UVL file found` | Fetch the model with [`spl:fetch`](/cli/spl/fetch) |
| `'<feature>' is not declared in this product.` | Check the name, and that `SPLENT_ENV` selects the list that declares it |

Both exit 1.

---

## Requirements

- A selected product (`SPLENT_APP`). With `--products` it is not needed.
- With `--products`, Docker running and internet.

---

## See also

- [Testing a whole product line](/foundations/testing-a-line) and [`product:test-matrix`](/cli/product/test-matrix) test the products a line allows, exist or not.
- [`feature:order`](/cli/feature/order) shows the load order the same constraints give.
- [`feature:remove`](/cli/feature/remove) removes a feature from the product.
