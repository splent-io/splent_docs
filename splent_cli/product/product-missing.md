---
layout: default
title: product:missing
parent: Product Inspection
grand_parent: SPLENT CLI
permalink: /cli/product/missing
nav_order: 4
---

# product:missing
{: .no_toc }

## Introduction

`product:missing` lists the features your SPL's UVL model requires, through its `=>` constraints, that your product does not declare. Run it when [`product:validate`](/cli/product/validate) says the selection is not satisfiable, then add them with `--add`. It needs a selected product (`SPLENT_APP`).

```bash
splent product:missing
```

```
UVL missing
Product  : my_shop
UVL      : /workspace/splent_spl_shop/shop_spl.uvl
Features : 12

Selected : app, billing, shop
Values   : sells_items (SHOP_SELLS = items)

Missing dependencies detected:
- billing requires sells_subscriptions

Values to set in [tool.splent.config]: SHOP_SELLS includes subscriptions
```

With nothing missing it prints `OK: no missing dependencies (implication constraints satisfied).`

---

## What it checks

The selection is the one `product:validate` checks. That is `[tool.splent].features`, plus `features_dev` or `features_prod` for the current `SPLENT_ENV` (`dev` when unset), plus the nodes your parameter values select ([In the feature model](/foundations/feature-settings#in-the-feature-model)).

A parameter node a constraint asks for has no package, so it is never a feature to add. The command names the value to set in `[tool.splent.config]` instead.

---

## Adding what is missing
{: #add }

```bash
splent product:missing --add
```

```
Missing features (by name):
- billing

Will add to pyproject [tool.splent].features
- splent-io/splent_feature_billing

Add these entries to pyproject.toml? [y/N]:
```

It follows the `A => B` constraints all the way down, so it also adds what the new features need. `--yes` skips the question.

It backs up `pyproject.toml.bak` and appends each entry to `[tool.splent].features` as `org/package`, with no version. Pin it later with [`feature:attach`](/cli/feature/attach). Only those entries change. Comments, blank lines, key order and quote style stay as they were. When the edit cannot be made exactly, it writes nothing, prints `<path> was left as it was, because <reason>` and exits 1.

A feature already declared in `features`, `features_dev` or `features_prod` is never added again.

```
Not added: <name> is already declared in <list>.
No changes needed (entries already present).
```

Once it has added features, it brings the product's forge workflows in step, as [`product:sync-template --ci`](/cli/product/sync-template) would.

---

## Failing a pipeline

```bash
splent product:missing --fail
```

`--fail` exits with 2 when a dependency is missing. Without it the command always exits 0.

---

## Reference

| Option | Description |
|--------|-------------|
| `--pyproject PATH` | Read this `pyproject.toml` instead of the product's |
| `--fail` | Exit with 2 when a dependency is missing. Not with `--add` |
| `--add` | Add the missing features to `pyproject.toml`, after asking |
| `--yes` | With `--add`, do not ask |
| `--default-org ORG` | With `--add`, accepted and ignored. Entries are always `org/package` |

A feature in `pyproject.toml` that the model does not have stops the command with `pyproject contains features not present in UVL: ...`.
