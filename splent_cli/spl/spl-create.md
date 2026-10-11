---
layout: default
title: "spl:create"
parent: SPL
grand_parent: SPLENT CLI
permalink: /cli/spl/create
nav_order: 1
---

# spl:create
{: .no_toc }

Starts a new SPL model in `splent_spl_<name>/`, at the workspace root next to the `splent_feature_<name>/` directories. The model is yours, can be its own git repository, and is the source of truth until you publish it. It runs in **detached mode**, since the model belongs to the workspace, not to a product.

---

## Example

```
splent spl:create cms_spl
```

The `_spl` suffix is dropped from the directory, so `cms_spl` is edited in `splent_spl_cms/`. A repository cloned as `splent_spl_cms_spl/` is found too.

---

## What it creates

| File | Contents |
|------|----------|
| `metadata.toml` | `[spl]` name and description, and an `[spl.uvl]` block with the mirror, empty DOI, concept DOI and version fields, and the file name |
| `<name>.uvl` | A minimal valid model, the root feature alone, with no empty `mandatory` or `optional` group (UVL rejects them). Indented with tabs, like [`spl:add-feature`](/cli/spl/add-feature) writes |
| `.gitignore` | Ignores `*.uvl.bak`, the backups `spl:add-feature` leaves. The model itself is tracked |

A new model has no DOI, and everything works without one. [`spl:publish`](/cli/spl/publish) fills it in the first time you publish.

## Special cases

- **An invalid name.** It must match `[a-z_][a-z0-9_]*` and not be a UVL keyword (`namespace`, `features`, `imports`, `include`, `constraints`, `as`, `mandatory`, `optional`, `alternative`, `or`, `cardinality`, `true`, `false`). It creates nothing and exits 1.
  ```
    'CMS-spl' is not a valid SPL name. Use lowercase letters, digits and underscores, starting with a letter or underscore, for example cms_spl.
  ```
- **A line that already has a DOI**, from a product pin, the cache, a working copy or the sample line the CLI ships. An empty working copy would win over the cache for every product of the line, so it is refused.
  ```
    SPL 'sample_splent_spl' is already published (DOI 10.5281/zenodo.23076870).
    To change it, download it and edit it in a working copy with splent spl:fetch sample_splent_spl and then splent spl:add-feature sample_splent_spl <feature>.
  ```
- **A working copy that exists.** Refused with `SPL '<name>' already exists at <path>`.

## See also

- [`spl:add-feature`](/cli/spl/add-feature) grows the model.
- [`spl:publish`](/cli/spl/publish) publishes it and gets a DOI.
