---
layout: default
title: check:vendor
parent: Check
grand_parent: SPLENT CLI
permalink: /cli/check/vendor
nav_order: 12
---

# check:vendor
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`check:vendor` finds Keenthemes code, the Metronic theme and its icons, in your selected product and its features. Metronic's licence does not allow redistributing it, so no product or feature may carry it.

```bash
splent check:vendor
```

```
  check:vendor  my_first_app
  ------------------------------------------------------------
  splent_feature_reports@v0.1.1  (src/)
    ✗ splent_io/splent_feature_reports/assets/js/charts.js:2  ki-duotone, data-kt- (6 matches)
    ✗ splent_io/splent_feature_reports/hooks.py:21  ki-duotone (1 match)
    ✗ splent_io/splent_feature_reports/templates/reports/index.html:26  ki-duotone, data-kt- (10 matches)
  splent_feature_reviews@v0.1.0  (src/)
    ✗ splent_io/splent_feature_reviews/templates/reviews/_review_widget.html:10  ki-duotone (4 matches)

  ✗ 4 files with Keenthemes code, in 2 features
    Replace it with Bootstrap, feather icons or code of your own. In a feature, that takes a release the product then pins.
```

Each line gives the file, its first match, the patterns found and how many. It exits 1 when anything is found, else it ends with `✅ No Keenthemes code in <product> or its <n> features`.

---

## Running it in CI

The validate job of `splent-validate.yml` runs `splent check:vendor` and fails until the last file is gone. Once it passes, add the step to an existing workflow with [`product:sync-template --ci`](/cli/product/sync-template#continuous-integration).

---

## Reference

It needs a selected product (`SPLENT_APP`).

| Option | Description |
|--------|-------------|
| `--warn` | Report the same files, marked `⚠️`, and exit 0. For a product that is still moving off Keenthemes |
| `--all` | List every file found. Without it each place lists ten and counts the rest |

### What it looks for

| Pattern | What it is |
|---------|------------|
| `KTUtil`, `KTComponents`, `KTApp`, `KTMenu`, `KTStepper` | The globals of Metronic's JavaScript, at the start of a word |
| `ki-duotone`, `ki-outline`, `ki-solid` | The classes of Keenicons, its icon font |
| `data-kt-` | Its data attributes |
| `keenthemes`, `Metronic` | The names in any case, `Metronic` as a whole word |
| `duotune`, `keenicons`, `keenthemes` or `metronic` in the file's path | Files with no mark inside, such as the Duotune SVG icons. Reported as `duotune in its path` |

### Where it looks

| Place | What is searched |
|-------|------------------|
| The product | Its whole tree, except `features/`, `instance/` and `uploads/` |
| Each feature in `features`, `features_dev` and `features_prod` | The `src/` of the copy the product runs, pinned or editable |

It leaves out `tests/`, `node_modules/`, `__pycache__/`, hidden folders and binary files.

A feature with no local copy is not searched, and the output says so with `ℹ️  Not searched, no local copy: <features>`. Run [`splent product:resolve`](/cli/product/resolve) first.
