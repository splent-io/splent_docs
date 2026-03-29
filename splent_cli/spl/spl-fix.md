---
layout: default
title: "spl:fix"
parent: SPL
grand_parent: SPLENT CLI
permalink: /cli/spl/fix
nav_order: 9
---

# spl:fix
{: .no_toc }

Interactive wizard to add missing UVL constraints based on code analysis.

---

## Usage

```
splent spl:fix
```

---

## Description

Cross-checks feature imports against existing UVL constraints and offers to add the missing ones interactively.

For each feature in the product, it:

1. Scans source code for imports of other `splent_feature_*` packages.
2. Compares detected dependencies against constraints already declared in the `.uvl` file.
3. For each missing constraint (e.g. `profile => auth`), prompts the developer to add it.

This ensures the UVL model stays in sync with the actual code dependencies without manual editing.

---

## Example

```
splent spl:fix

  Scanning feature imports...

  splent_feature_profile imports splent_feature_auth
    → constraint "profile => auth" not in UVL
    Add it? [Y/n]: y
    ✅ Added: profile => auth

  splent_feature_confirmemail imports splent_feature_auth
    → constraint "confirmemail => auth" already exists
    ✔ OK

  1 constraint(s) added.
```

---

## Requirements

- A product must be selected (`SPLENT_APP` set).
- A UVL file must exist for the product.

---

## See also

- [`product:validate`](/cli/product/validate) — validate UVL model syntax
- [`spl:deps`](/cli/uvl/deps) — show dependency tree from UVL
- [`check:deps`](/cli/check/deps) — validate code imports match UVL constraints
