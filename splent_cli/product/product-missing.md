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

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`product:missing` lists the features your product lacks according to the `=>` constraints of its SPL's UVL model, and adds them with `--add`. Run it when [`product:validate`](/cli/product/validate) says the selection is not satisfiable.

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

A constraint can also ask for a parameter value, as here. Set it in `[tool.splent.config]`, since there is no feature to add (see [In the feature model](/foundations/feature-settings#in-the-feature-model)).

With nothing missing it prints `OK: no missing dependencies (implication constraints satisfied).`

It checks `[tool.splent].features`, plus `features_dev` or `features_prod` for the current `SPLENT_ENV` (`dev` when unset).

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

It also adds what the new features need. Each entry is `org/package` with no version, so pin it later with [`feature:attach`](/cli/feature/attach).

The old file is saved as `pyproject.toml.bak`. Comments, blank lines, key order and quote style stay as they were. When the edit cannot be made exactly, it writes nothing, prints `<path> was left as it was, because <reason>` and exits 1.

A feature declared in another of the three lists is not added again.

```
Not added: <name> is already declared in <list>.
No changes needed (entries already present).
```

It then updates the product's forge workflows, as [`product:sync-template --ci`](/cli/product/sync-template) would.

---

## Reference

| Option | Description |
|--------|-------------|
| `--pyproject PATH` | Read this `pyproject.toml` instead of the product's |
| `--fail` | Exit with 2 when a dependency is missing, for a pipeline. Without it the exit is 0. Not with `--add` |
| `--add` | Add the missing features to `pyproject.toml`, after asking |
| `--yes` | With `--add`, do not ask |
| `--default-org ORG` | With `--add`, accepted and ignored. Entries are always `org/package` |

It needs a selected product (`SPLENT_APP`). A feature in `pyproject.toml` that the model does not have stops it with `pyproject contains features not present in UVL: ...`.
