---
layout: default
title: "spl:pin"
parent: SPL
grand_parent: SPLENT CLI
permalink: /cli/spl/pin
nav_order: 12
---

# spl:pin
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`spl:pin` records, by DOI, which model of its product line the active product derives from.

```bash
splent spl:pin sample_splent_spl
```

```
  my_first_app now pins sample_splent_spl
    doi          10.5281/zenodo.23076870
    concept doi  10.5281/zenodo.18873371
    version      v4
    recorded in  /workspace/my_first_app/pyproject.toml
```

The product's `pyproject.toml` now holds the pin.

```toml
[tool.splent]
spl = "sample_splent_spl"

[tool.splent.spl_model]
mirror = "uvlhub.io"
doi = "10.5281/zenodo.23076870"
concept_doi = "10.5281/zenodo.18873371"
version = "v4"
file = "sample_splent_spl.uvl"
```

`doi` pins the exact model. `concept_doi` names the line across versions, and [`spl:outdated`](/cli/spl/outdated) uses it to find a newer one. `file` is the model's name on UVLHub, not always `<name>.uvl`.

---

## Variants

| You want | Run |
|----------|-----|
| The version you just published with [`spl:publish`](/cli/spl/publish) | `splent spl:pin my_spl` |
| An exact version, older ones included | `splent spl:pin my_spl --doi 10.5281/zenodo.10000002` |
| Another product, without selecting it | `SPLENT_APP=my_other_product splent spl:pin my_spl` ([one command](/cli/product/select#another-product-for-one-command)) |
| To move the product to another line | `splent spl:pin web_spl --switch --doi 10.5281/zenodo.10000009` |

Without `--doi`, it takes the model this workspace holds, the working copy or else the newest cache entry, and shows what the product pinned before. A product that pins nothing yet may also take the pin the CLI ships for `sample_splent_spl`. Another product's pin is never used.

```
  my_product now pins my_spl
    was          2 (10.5281/zenodo.10000002)
    doi          10.5281/zenodo.10000003
    version      3
```

Without `--doi` it only moves a product forward. A product pinning a newer model keeps it (`Keeping it.`). When the version labels do not show which is newer, it writes nothing and prints the `--doi` to pass.

With `--doi`, the version and file come only from a source that records the same DOI. Set the rest with `--concept-doi`, `--version` and `--mirror`.

---

## Reference

It needs an active product (`SPLENT_APP`), and writes into its `pyproject.toml`. The `[tool.splent.spl_model]` block is replaced, comments above it included. A failure changes nothing.

### Arguments and options

| Argument / Option | Description |
|-------------------|-------------|
| `<spl_name>` | The line. Optional when the product names one under `[tool.splent].spl`, which is written when it names none |
| `--doi` | The version DOI to pin, the one that gets downloaded |
| `--concept-doi` | The line's DOI, stable across versions |
| `--version` | A version label, for people reading the file |
| `--mirror` | The mirror. Defaults to `uvlhub.io` |
| `--switch` | Move the product to another line, updating `[tool.splent].spl` |

### Messages

| Message | What to do |
|---------|------------|
| `'<product>' does not name an SPL.` | Pass the line's name |
| `'<product>' declares the SPL '<a>', not '<b>'.` | Pass `--switch` with the new line's `--doi` |
| `Nothing shows the workspace model is newer` | Name the DOI with `--doi` |
| `Nothing records a DOI for '<name>'.` | A warning. The pin is written, but a clone of the product cannot download the model until you publish it |

See also [Where a model lives](/cli/spl#where-a-model-lives).
