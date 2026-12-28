---
layout: default
title: product:configure
parent: Product Setup
grand_parent: SPLENT CLI
permalink: /cli/product/configure
nav_order: 3
---

# product:configure
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`product:configure` asks you which features of the product line your product takes, and writes them to `pyproject.toml`. It applies the constraints of the UVL model as you answer. It is interactive and has no options.

```bash
splent product:configure
```

```
  SPL Configurator · my_spl
  ───────────────────────────────────────────────────────

  Mandatory (auto-selected):
    ✓ landing
    ✓ notes

    session_type  (pick exactly one)
      1) sessions_in_cache  (requires: cache)
      2) sessions_on_disk
      Select [1-2] [1]: 1
        ↳ cache  (auto-selected)
      → sessions_in_cache

    Optional features:

    Include reports? [y/N]: y
    Include followers?  (requires: mailer ✓) [y/N]: y

  ─── Configuration ───
  ...

  Validating configuration... satisfiable

  Apply this configuration? (attach features to product) [y/N]: y

    splent-io/splent_feature_cache@v1.0.1
    splent-io/splent_feature_followers@v1.2.10
    ...

  Configuration applied.

  Next: download and link features with:
     splent product:resolve
```

This example uses the `my_spl` of [UVL feature model](/foundations/sources-of-truth/uvl#format). Run [`product:resolve`](/cli/product/resolve) next.

---

## The questions
{: #groups }

| Group | Meaning | Prompt |
|-------|---------|--------|
| mandatory | Always selected | None |
| optional | Your choice | Yes or no |
| alternative | Exactly one of N | A numbered list |
| or | One or more of N | Yes or no for each, minimum enforced |
| cardinality | `[n..m]` of N | Yes or no for each, minimum and maximum enforced |

A feature cardinality is shown, but clones are not supported.

### Constraints
{: #constraint-propagation }

Each answer can select or block other features.

```
    Include followers?  (requires: + mailer)  [y/N]: y
      ↳ mailer  (auto-selected)
    ✓ cache  (auto-selected by dependency)
    ✗ sessions_on_disk  (blocked by constraint)
```

| Rule | Example |
|------|---------|
| A selected and `A => B` selects B | Selecting `followers` selects `mailer` |
| A selected child selects its parents | A leaf activates its ancestors |
| A selected parent selects its mandatory children | A group parent adds its mandatory children |
| A selected and `A excludes B` blocks B | Selecting `sessions_on_disk` blocks `cache` |
| B blocked and `A => B` blocks A | A blocked `cache` blocks `sessions_in_cache` |

`A <=> B` works too. You are not asked about a feature that is already selected or blocked.

### Parameters
{: #parameters }

You are never asked about a node that stands for a parameter of a feature or one of its values (see [In the feature model](/foundations/feature-settings#in-the-feature-model)). Your product's values select them after the last question, and the summary shows which value selected each.

```
    ✓ notes
      ✓ notes_order
        ✓ notes_newest  (NOTES_ORDER = newest)
```

The values come from the product's `[tool.splent.config]`, else each feature's default. To change one, edit `[tool.splent.config]` and run the command again. [`product:params`](/cli/product/params) shows the values in force.

---

## What it writes

It writes `features`, `features_dev` and `features_prod` under `[tool.splent]`, by the `env` each feature's contract declares. The old file is saved as `pyproject.toml.bak`. The links in `<product>/features/` are removed, and `product:resolve` creates them again.

Only the feature lists change. Comments, blank lines, key order and quote style stay as they were. When the edit cannot be made exactly, nothing is written and the command prints `<path> was left as it was, because <reason>`. An unsatisfiable configuration is reported and not written either.

### Versions
{: #versions }

Each feature gets the first version found here.

1. The cache. The last `<package>@<version>` directory in `.splent_cache/features/<org>/`, sorted by name, so `v1.9.0` wins over `v1.10.0`.
2. PyPI, through `pip index versions <package>`.
3. None. It warns and writes the feature without a version, which `product:build` refuses. Cache or publish the feature and run the command again.

---

## Requirements

- A selected product (`SPLENT_APP`) with `[tool.splent].spl` set.
- The SPL model in a working copy `splent_spl_<name>/`, in the cache, or reachable by the DOI under `[tool.splent.spl_model]`.
- Flamapy (`pip install flamapy`).

To complete a selection without the questions, use [`product:missing --add`](/cli/product/missing#add). To check it, use [`product:validate`](/cli/product/validate).
