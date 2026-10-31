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

## Introduction

`spl:pin` records, by DOI, which model of its product line the active product derives from. A name alone cannot be downloaded, so with the DOI in the product, deriving it needs only its repository and UVLHub.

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

`doi` pins the exact model, as `org/repo@version` pins a feature. `concept_doi` names the line across versions, which lets [`spl:outdated`](/cli/spl/outdated) ask UVLHub whether a newer one exists.

---

## Moving to the version you just published

```bash
splent spl:pin my_spl
```

```
  my_product now pins my_spl
    was          2 (10.5281/zenodo.10000002)
    doi          10.5281/zenodo.10000003
    concept doi  (none)
    version      3
    recorded in  /workspace/my_product/pyproject.toml
```

Without `--doi`, the command adopts the model this workspace holds, the working copy or else the newest cache entry. Right after [`spl:publish`](/cli/spl/publish), that is the DOI just minted. The `was` line shows only when the DOI changes.

It only moves a product forward. A product that pins a newer model keeps it and the command says `Keeping it.` When the version labels do not show which is newer, it refuses and writes nothing.

```
Error: 'my_product' pins my_spl draft (10.5281/zenodo.10000004), and this workspace holds 3 (10.5281/zenodo.10000003). Nothing shows the workspace model is newer, so nothing was written.
  To pin it anyway, name the DOI: splent spl:pin my_spl --doi 10.5281/zenodo.10000003
```

A product that pins nothing yet takes what the workspace holds, or the pin the CLI ships for `sample_splent_spl`. Another product's pin is never adopted.

---

## Pinning an exact version

```bash
splent spl:pin my_spl --doi 10.5281/zenodo.10000002
```

`--doi` pins exactly that DOI, older ones included, which is what reproducing an older build needs. The version and file are taken only from a source that records the same DOI. Set the rest with `--concept-doi`, `--version` and `--mirror` when nothing records them.

---

## Pinning another product without selecting it

```bash
SPLENT_APP=my_other_product splent spl:pin my_spl
```

`SPLENT_APP=<product>` names the product for [this one command](/cli/product/select#another-product-for-one-command) and keeps your selection.

---

## Moving a product to another line

```bash
splent spl:pin web_spl --switch --doi 10.5281/zenodo.10000009
```

A pin of another line is refused, since the name and the DOI would point at different models. `--switch` also moves `[tool.splent].spl` to the new line.

---

## Advanced

{: .note }
> The `[tool.splent.spl_model]` block is replaced, comments above it included, or appended at the end of the file, never inside `[tool.splent]`. A product that names no line gets `spl = "<name>"` in the same edit.

{: .note }
> `file` is the model's file name on UVLHub, which is not always `<name>.uvl`. The new text is parsed and checked before an atomic write, so a failure leaves `pyproject.toml` as it was.

---

## Reference

### Arguments and options

| Argument / Option | Description |
|-------------------|-------------|
| `<spl_name>` | The line. Optional when the product names one under `[tool.splent].spl` |
| `--doi` | The version DOI to pin, the one that gets downloaded |
| `--concept-doi` | The line's DOI, stable across versions. Used to report drift |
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

---

## Requirements

- An active product (`SPLENT_APP`). The command writes into its `pyproject.toml`.

---

## See also

- [`spl:publish`](/cli/spl/publish) mints the DOI.
- [`spl:outdated`](/cli/spl/outdated) shows which products fell behind.
- [Where a model lives](/cli/spl#where-a-model-lives).
